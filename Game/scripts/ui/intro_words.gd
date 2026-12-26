extends Control
## Drawing surface above the pictures of a film.


func _draw() -> void:
	(get_parent() as Film).draw_words(self)
