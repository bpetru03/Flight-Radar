from flask import Flask, render_template, request, redirect, url_for, session
import requests, folium, json
from functions import filter_by_bbox
from world import build_world
from db import init_db, get_user, get_all_users, create_user, delete_user

app = Flask(__name__)
app.secret_key = "supersecretkey"
init_db()

WORLD = build_world()

PLANES_DATA = []
LAST_UPDATE = 0


def load_planes_from_file():

    global PLANES_DATA, LAST_UPDATE
    import time
    import os

    try:
        if os.path.exists("planes.json"):
            with open("planes.json", "r") as f:
                PLANES_DATA = json.load(f)
            LAST_UPDATE = time.time()
            print(f"✓ Loaded {len(PLANES_DATA)} planes from file")
            return PLANES_DATA
        else:
            print("✗ planes.json not found - run download_planes.py first")
            return []
    except Exception as e:
        print(f"✗ Error loading planes: {e}")
        return []



load_planes_from_file()


@app.route("/", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        u = get_user(request.form["username"])
        if u and u[2] == request.form["password"]:
            session["logged_in"] = True
            session["role"] = u[3]

            if u[3] == "admin":
                return redirect("/admin")
            return redirect("/radar")
        error = "Invalid login"
    return render_template("login.html", error=error)


@app.route("/admin")
def admin():
    if not session.get("logged_in") or session.get("role") != "admin":
        return redirect("/")

    users = get_all_users()
    return render_template("admin.html", users=users)


@app.route("/admin/create", methods=["POST"])
def admin_create():
    if not session.get("logged_in") or session.get("role") != "admin":
        return redirect("/")

    username = request.form.get("username")
    password = request.form.get("password")
    role = request.form.get("role")

    try:
        create_user(username, password, role)
    except:
        pass

    return redirect("/admin")


@app.route("/admin/delete/<int:user_id>", methods=["POST"])
def admin_delete(user_id):
    if not session.get("logged_in") or session.get("role") != "admin":
        return redirect("/")

    delete_user(user_id)
    return redirect("/admin")


@app.route("/radar")
def radar():
    global PLANES_DATA

    if not session.get("logged_in"):
        return redirect("/")

    if session.get("role") == "admin":
        return redirect("/admin")

    role = session["role"]
    continent_name = request.args.get("continent", "Europe")
    sector = request.args.get("sector", "All")
    show_sectors = request.args.get("show_sectors") == "on"
    selected_country = request.args.get("country", "All")
    selected_plane = request.args.get("plane", "All")
    manual_plane = request.args.get("plane_search", "")

    continent = WORLD[continent_name]
    bbox = continent.get_bbox()


    if sector != "All":
        sector_obj = continent.get_sectors().get(sector)
        if sector_obj:
            bbox = sector_obj.get_bbox()


    planes = filter_by_bbox(PLANES_DATA, **bbox)


    countries = sorted(set(p[2] for p in planes if p[2]))
    plane_callsigns = sorted(set(p[1] for p in planes if p[1]))


    if selected_country != "All":
        planes = [p for p in planes if p[2] == selected_country]


    if selected_plane != "All":
        planes = [p for p in planes if p[1] == selected_plane]


    if manual_plane:
        planes = [p for p in planes if p[1] and manual_plane.upper() in p[1]]

    m = folium.Map(location=[(bbox["min_lat"] + bbox["max_lat"]) / 2,
                             (bbox["min_lon"] + bbox["max_lon"]) / 2],
                   zoom_start=4)

    if role == "traffic_controller" and show_sectors:
        for s in continent.get_sectors().values():
            folium.Polygon(
                locations=s.polygon,
                popup=s.name,
                color="blue",
                fill=False
            ).add_to(m)

    for p in planes[:500]:
        if p[5] and p[6]:

            callsign = p[1].strip() if p[1] else "Unknown"
            country = p[2] if p[2] else "Unknown"
            altitude = f"{p[7]:.0f}m" if p[7] else "Unknown"
            velocity = f"{p[9]:.1f}m/s" if p[9] else "Unknown"
            track = f"{p[10]:.1f}°" if p[10] else "Unknown"
            vertical_rate = f"{p[11]:.1f}m/s" if p[11] else "Unknown"
            on_ground = "Yes" if p[8] else "No"

            popup_text = f"""
            <b>{callsign}</b><br>
            Country: {country}<br>
            Altitude: {altitude}<br>
            Velocity: {velocity}<br>
            Track: {track}<br>
            Vertical Rate: {vertical_rate}<br>
            On Ground: {on_ground}
            """

            folium.Marker(
                [p[6], p[5]],
                popup=folium.Popup(popup_text, max_width=250),
                tooltip=callsign
            ).add_to(m)

    return render_template(
        "radar.html",
        map_html=m._repr_html_(),
        continents=WORLD.keys(),
        selected_continent=continent_name,
        countries=countries,
        selected_country=selected_country,
        planes=plane_callsigns,
        selected_plane=selected_plane,
        manual_plane=manual_plane,
        sectors=continent.get_sectors().keys(),
        selected_sector=sector,
        show_sectors=show_sectors,
        role=role
    )


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/test")
def test_api():

    europe = WORLD["Europe"]
    bbox = europe.get_bbox()
    filtered = filter_by_bbox(PLANES_DATA, **bbox)

    return {
        "status": "✓ Success",
        "total_planes": len(PLANES_DATA),
        "europe_bbox": bbox,
        "filtered_planes_in_europe": len(filtered),
        "sample": PLANES_DATA[0] if PLANES_DATA else None
    }


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )