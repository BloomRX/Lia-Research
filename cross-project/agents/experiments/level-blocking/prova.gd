extends SceneTree

const TILE: float = 1.0
const BODY_RADIUS: float = 0.58
const BODY_HEIGHT: float = 1.6
const DIRS: Array[Vector2i] = [Vector2i.RIGHT, Vector2i.DOWN, Vector2i.UP, Vector2i.LEFT]
const FIXTURES := [
	{
		"id": "open-3m",
		"rows": ["#########", "#.......#", "#.S...G.#", "#.......#", "#########"],
		"expect_grid": true,
		"expect_physics": true,
	},
	{
		"id": "choke-1m",
		"rows": ["#########", "#...#...#", "#.S...G.#", "#...#...#", "#########"],
		"expect_grid": true,
		"expect_physics": false,
	},
	{
		"id": "blocked",
		"rows": ["#########", "#...#...#", "#.S.#.G.#", "#...#...#", "#########"],
		"expect_grid": false,
		"expect_physics": false,
	},
]

func _initialize() -> void:
	call_deferred("probe")

func layouts(rows: Array) -> Dictionary:
	var cells: Dictionary = {}
	var start := Vector2i(-1,-1)
	var goal := Vector2i(-1,-1)
	for z in rows.size():
		for x in rows[z].length():
			var p := Vector2i(x,z)
			var c: String = rows[z][x]
			cells[p] = c
			if c == "S":
				start = p
			elif c == "G":
				goal = p
	return {"cells": cells, "start": start, "goal": goal}

func grid_route(cells: Dictionary, start: Vector2i, goal: Vector2i,
		passable: Callable, pass_edge: Callable) -> Array[Vector2i]:
	var pending: Array[Vector2i] = [start]
	var prev: Dictionary = {start: start}
	if not passable.call(start) or not passable.call(goal):
		return []
	while not pending.is_empty():
		var p: Vector2i = pending.pop_front()
		if p == goal:
			var found: Array[Vector2i] = [goal]
			while found[-1] != start:
				found.append(prev[found[-1]])
			found.reverse()
			return found
		for d in DIRS:
			var q := p + d
			if prev.has(q) or cells.get(q, "#") == "#":
				continue
			if not passable.call(q) or not pass_edge.call(p,q):
				continue
			prev[q] = p
			pending.append(q)
	return []

func world_position(p: Vector2i) -> Vector3:
	return Vector3(p.x * TILE, 1.0, p.y * TILE)

func build_walls(arena: Node3D, cells: Dictionary) -> void:
	var box := BoxShape3D.new()
	box.size = Vector3(TILE, 2.0, TILE)
	for p: Vector2i in cells:
		if cells[p] != "#":
			continue
		var wall := StaticBody3D.new()
		var collider := CollisionShape3D.new()
		wall.name = "wall_%d_%d" % [p.x,p.y]
		wall.position = world_position(p)
		collider.shape = box
		wall.add_child(collider)
		arena.add_child(wall)

func probe() -> void:
	var results: Array[Dictionary] = []
	var ok := true
	for f: Dictionary in FIXTURES:
		var layout := layouts(f.rows)
		var arena := Node3D.new()
		root.add_child(arena)
		build_walls(arena, layout.cells)
		await physics_frame
		await physics_frame
		var space := arena.get_world_3d().direct_space_state
		var capsule := CapsuleShape3D.new()
		capsule.radius = BODY_RADIUS
		capsule.height = BODY_HEIGHT
		var query := PhysicsShapeQueryParameters3D.new()
		query.shape = capsule
		var clear := func(p: Vector2i) -> bool:
			query.transform = Transform3D(Basis.IDENTITY,world_position(p))
			query.motion = Vector3.ZERO
			return space.intersect_shape(query,1).is_empty()
		var sweep := func(p: Vector2i,q: Vector2i) -> bool:
			query.transform = Transform3D(Basis.IDENTITY,world_position(p))
			query.motion = world_position(q)-world_position(p)
			var intervals := space.cast_motion(query)
			return intervals.size() == 2 and intervals[0] >= 0.999
		var unfiltered := grid_route(layout.cells,layout.start,layout.goal,
			func(_p): return true, func(_p,_q): return true)
		var filtered := grid_route(layout.cells,layout.start,layout.goal,clear,sweep)
		var at_fault: Array[String] = []
		for p in unfiltered:
			if not clear.call(p):
				at_fault.append("%d,%d" % [p.x,p.y])
		ok = ok and (not unfiltered.is_empty()) == f.expect_grid
		ok = ok and (not filtered.is_empty()) == f.expect_physics
		results.append({
			"id": f.id,
			"grid_route_cells": unfiltered.size(),
			"physics_route_cells": filtered.size(),
			"overlaps_on_grid_route": at_fault,
		})
		arena.queue_free()
		await process_frame
	print(JSON.stringify({
		"godot": Engine.get_version_info()["string"],
		"tile_m": TILE,
		"agent_diameter_m": BODY_RADIUS*2.0,
		"results": results,
		"pass": ok,
	}))
	quit(0 if ok else 1)
