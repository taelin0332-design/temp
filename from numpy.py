import folium

m = folium.Map(location=[37.61119807384533, 126.91731049700418],zoom_start=18)
# 기본 마커
folium.Marker(
    [37.61119807384533, 126.91731049700418],
    popup="Subway",
    tooltip="구산역",
    icon=folium.Icon(color="black", icon="fa-solid fa-bus", prefix="fa-solid")
).add_to(m)

print("hello")
# 원형 마커
folium.CircleMarker(
  [37.61020411781574, 126.9133136519163],
  radius=100,
  color="#adcdff",
  fill_color ="#1c73ff",
  popup="CircleMarker",
  tooltip="tooltip"
).add_to(m)

m.add_child(folium.ClickForMarker(popup="내가 클릭한 곳"))

# 클릭한 곳의 위도와 경도 표시
m.add_child(folium.LatLngPopup())

               
m.save("map.html")