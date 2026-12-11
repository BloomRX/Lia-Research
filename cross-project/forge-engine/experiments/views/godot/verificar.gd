extends SceneTree

func _initialize() -> void:
	var argumentos := OS.get_cmdline_user_args()
	if argumentos.size() != 1:
		push_error("Forneça um PNG por caminho absoluto após --.")
		quit(2)
		return
	var imagem := Image.load_from_file(argumentos[0])
	if imagem == null or imagem.is_empty():
		quit(1)
		return
	imagem.convert(Image.FORMAT_RGBA8)
	var reais := imagem.get_data()
	var alfa := {"zero": 0, "parcial": 0, "opaco": 0}
	for i in range(3, reais.size(), 4):
		var categoria := "zero" if reais[i] == 0 else ("opaco" if reais[i] == 255 else "parcial")
		alfa[categoria] += 1
	var sha := HashingContext.new()
	sha.start(HashingContext.HASH_SHA256)
	sha.update(reais)
	print(JSON.stringify({"rgba8_sha256": sha.finish().hex_encode(),
		"alfa": alfa, "w": imagem.get_width(), "h": imagem.get_height(),
		"versao": Engine.get_version_info().get("string")}))
	quit(0)
