"""
Flask API server and dashboard host for Bike Market Analysis.
Provides SQLite-backed summary, bike record, and analytics endpoints
consumed by frontend/js/dashboard.js and frontend/js/chart.js.
"""

from pathlib import Path
import sqlite3
import sys
from typing import Any, Dict, List, Optional, Tuple

# Ensure project root is importable when executed directly (e.g. VS Code Run button)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from backend.config.settings import DB_PATH, FRONTEND_DIR

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})


def get_db_connection() -> sqlite3.Connection:
    """Open a read-ready SQLite connection with dictionary-style row access."""
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"SQLite database not found at {DB_PATH}. "
            "Run backend/database/db_manager.py first."
        )
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def query_all(sql: str, params: Tuple[Any, ...] = ()) -> List[Dict[str, Any]]:
    """Execute a SELECT query and return all rows as a list of dictionaries."""
    connection = get_db_connection()
    try:
        rows = connection.execute(sql, params).fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def query_one(sql: str, params: Tuple[Any, ...] = ()) -> Optional[Dict[str, Any]]:
    """Execute a SELECT query and return a single row as a dictionary."""
    connection = get_db_connection()
    try:
        row = connection.execute(sql, params).fetchone()
        return dict(row) if row is not None else None
    finally:
        connection.close()


# ==========================================
# FRONTEND STATIC ROUTES
# ==========================================

@app.route("/")
def serve_dashboard():
    """Serve the main dashboard HTML page."""
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/css/<path:filename>")
def serve_css(filename: str):
    """Serve frontend stylesheet files."""
    return send_from_directory(FRONTEND_DIR / "css", filename)


@app.route("/js/<path:filename>")
def serve_js(filename: str):
    """Serve frontend JavaScript files."""
    return send_from_directory(FRONTEND_DIR / "js", filename)


@app.route("/assets/<path:filename>")
def serve_assets(filename: str):
    """Serve frontend static assets."""
    return send_from_directory(FRONTEND_DIR / "assets", filename)


# ==========================================
# API ENDPOINTS
# ==========================================

@app.route("/api/health", methods=["GET"])
def health_check():
    """Verify API server and SQLite database connectivity."""
    summary = query_one("SELECT COUNT(*) AS total_bikes FROM bikes")
    return jsonify({
        "status": "ok",
        "database": str(DB_PATH.name),
        "total_bikes": summary["total_bikes"] if summary else 0,
    })


@app.route("/api/dashboard/summary", methods=["GET"])
def get_dashboard_summary():
    """Return top-level KPI metrics for dashboard summary cards."""
    summary = query_one(
        """
        SELECT
            COUNT(*) AS total_bikes,
            COUNT(DISTINCT brand) AS total_brands,
            ROUND(AVG(mileage_kmpl), 2) AS avg_mileage,
            ROUND(AVG(on_road_price_inr), 2) AS avg_on_road_price
        FROM bikes
        """
    )
    return jsonify(summary or {})


@app.route("/api/bikes", methods=["GET"])
def get_bikes():
    """Return bike records from SQLite, supporting optional query filters."""
    clauses: List[str] = []
    params: List[Any] = []

    brand = request.args.get("brand", "").strip()
    segment = request.args.get("segment", "").strip()
    year = request.args.get("year", "").strip()
    search = request.args.get("search", "").strip()
    limit = request.args.get("limit", "").strip()

    if brand:
        clauses.append("LOWER(brand) = LOWER(?)")
        params.append(brand)
    if segment:
        clauses.append("LOWER(segment) = LOWER(?)")
        params.append(segment)
    if year.isdigit():
        clauses.append("year = ?")
        params.append(int(year))
    if search:
        clauses.append("(LOWER(brand) LIKE LOWER(?) OR LOWER(model) LIKE LOWER(?))")
        pattern = f"%{search}%"
        params.extend([pattern, pattern])

    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    limit_sql = f"LIMIT {int(limit)}" if limit.isdigit() and int(limit) > 0 else ""

    sql = f"""
        SELECT
            brand, model, cc, segment, year, speedometer_type,
            top_speed_kmh, mileage_kmpl, fuel_tank_liters,
            factory_price_inr, gst_rate_pct, gst_amount_inr,
            ex_showroom_inr, on_road_price_inr, overall_score,
            price_increase_scenario_pct, buyer_behaviour, price_sensitivity
        FROM bikes
        {where_sql}
        ORDER BY brand ASC, model ASC, year DESC
        {limit_sql}
    """
    rows = query_all(sql, tuple(params))
    return jsonify({"count": len(rows), "data": rows})


@app.route("/api/analytics/brand-count", methods=["GET"])
def get_brand_count():
    """Return total bike record count grouped by brand."""
    rows = query_all(
        """
        SELECT
            brand,
            COUNT(*) AS total_bikes
        FROM bikes
        GROUP BY brand
        ORDER BY total_bikes DESC, brand ASC
        """
    )
    return jsonify({"data": rows})


@app.route("/api/analytics/segment-price", methods=["GET"])
def get_segment_price():
    """Return average on-road price grouped by market segment."""
    rows = query_all(
        """
        SELECT
            segment,
            ROUND(AVG(on_road_price_inr), 2) AS avg_price
        FROM bikes
        GROUP BY segment
        ORDER BY avg_price ASC
        """
    )
    return jsonify({"data": rows})


@app.route("/api/analytics/mileage", methods=["GET"])
def get_mileage_by_brand():
    """Return average fuel mileage (km/l) grouped by brand."""
    rows = query_all(
        """
        SELECT
            brand,
            ROUND(AVG(mileage_kmpl), 2) AS avg_mileage
        FROM bikes
        GROUP BY brand
        ORDER BY avg_mileage DESC, brand ASC
        """
    )
    return jsonify({"data": rows})


@app.route("/api/analytics/buyer-preference", methods=["GET"])
def get_buyer_preference():
    """Return bike distribution grouped by buyer_behaviour."""
    rows = query_all(
        """
        SELECT
            buyer_behaviour AS preference,
            COUNT(*) AS total_bikes
        FROM bikes
        GROUP BY buyer_behaviour
        ORDER BY total_bikes DESC, buyer_behaviour ASC
        """
    )
    return jsonify({"data": rows})


@app.errorhandler(Exception)
def handle_error(error: Exception):
    """Return structured JSON errors for unexpected server exceptions."""
    return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
