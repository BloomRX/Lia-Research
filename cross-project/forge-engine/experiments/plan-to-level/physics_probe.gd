extends SceneTree

func _initialize() -> void:
	call_deferred("probe")

func physical_query(space: PhysicsDirectSpaceState3D, capsule: CapsuleShape3D,
		a: Vector2, b: Vector2) -> bool:
	var q := PhysicsShapeQueryParameters3D.new()
	q.shape = capsule
	q.transform = Transform3D(Basis.IDENTITY, Vector3(a.x, 0.81, a.y))
	if not space.intersect_shape(q, 1).is_empty():
		return false
	q.motion = Vector3(b.x - a.x, 0, b.y - a.y)
	var sweep := space.cast_motion(q)
	return sweep.size() == 2 and sweep[0] >= 0.999

func xy(p: Array) -> Vector2:
	return Vector2(p[0], p[1])

func xyz(p: Array) -> Vector3:
	return Vector3(p[0], p[1], p[2])

func probe() -> void:
	var args := OS.get_cmdline_user_args()
	if args.size() != 1:
		push_error("Supply the compiler output folder after --")
		quit(2)
		return
	var directory := args[0]
	var outcomes := {}
	var ok := true
	for which in ["base", "revised", "narrow", "locked"]:
		var receipt = JSON.parse_string(FileAccess.get_file_as_string(directory.path_join(which + ".json")))
		var doc := GLTFDocument.new()
		var state := GLTFState.new()
		if doc.append_from_file(directory.path_join(which + ".gltf"), state) != OK:
			push_error("glTF import failed: " + which)
			quit(2)
			return
		var scene := doc.generate_scene(state)
		if scene == null:
			push_error("glTF scene generation failed: " + which)
			quit(2)
			return
		var arena := Node3D.new()
		root.add_child(arena)
		arena.add_child(scene)
		# Build collider proxies from the compiled parts, checking their imported transforms first.
		var matched := 0
		for part in receipt["parts"]:
			var imported := scene.find_child(part["id"], true, false) as Node3D
			if imported != null and imported.position.distance_to(xyz(part["position"])) < 0.00001 					and imported.scale.distance_to(xyz(part["size"])) < 0.00001:
				matched += 1
			if not part["collider"]:
				continue
			var body := StaticBody3D.new()
			body.position = xyz(part["position"])
			var node := CollisionShape3D.new()
			var shape := BoxShape3D.new()
			shape.size = xyz(part["size"])
			node.shape = shape
			body.add_child(node)
			arena.add_child(body)
		await physics_frame
		await physics_frame
		var world := arena.get_world_3d().direct_space_state
		var capsule := CapsuleShape3D.new()
		capsule.radius = receipt["radius"]
		capsule.height = 1.6
		var clearance := physical_query(world, capsule, xy(receipt["start"]), xy(receipt["goal"]))
		var route = receipt["route_xz"]
		var all_edges: bool = not route.is_empty()
		for i in range(1, route.size()):
			all_edges = all_edges and physical_query(world, capsule, xy(route[i - 1]), xy(route[i]))
		var should_pass: bool = which == "base" or which == "revised"
		var camera_count := scene.find_children("*", "Camera3D", true, false).size()
		var light_count := scene.find_children("*", "Light3D", true, false).size()
		var good: bool = (
			clearance == should_pass and all_edges == should_pass
			and matched == receipt["parts"].size() and camera_count == 2 and light_count == 1
		)
		outcomes[which] = {"expected_clear": should_pass, "sweep_clear": clearance,
			"grid_route_verified_in_physics": all_edges, "node_transforms_matched": matched,
			"cameras": camera_count, "lights": light_count, "pass": good}
		ok = ok and good
		arena.queue_free()
		await process_frame
	print(JSON.stringify({"godot": Engine.get_version_info()["string"], "pass": ok, "cases": outcomes}))
	quit(0 if ok else 1)
