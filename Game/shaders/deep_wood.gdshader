shader_type canvas_item;
// Trees and rocks further into the wood sink into the violet dark. One picture for every depth.

uniform vec3 tint : source_color = vec3(0.173, 0.110, 0.243);
uniform float depth : hint_range(0.0, 1.0) = 0.2;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	COLOR = vec4(mix(c.rgb, tint, depth), c.a);
}
