shader_type canvas_item;
// Water tiles that flow: short light strokes drift downstream in the same big pixels as the art, across tile borders.

varying vec2 world;

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

void vertex() {
	world = VERTEX;
}

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	vec2 p = floor(world / 2.0);
	float t = floor(TIME * 8.0);
	vec2 flow = vec2(p.x - floor(p.y * 0.55), p.y - t);         // the river runs down and to the right
	vec2 cell = floor(flow / vec2(9.0, 13.0));
	vec2 at = flow - cell * vec2(9.0, 13.0);
	float r = hash(cell);
	float stroke = step(0.72, r) * step(abs(at.x - floor(r * 57.0 - 41.0 + 0.5)), 0.5) * step(at.y, 3.0 + floor(r * 6.0));
	float water = step(0.09, c.b - c.r) * step(c.r, 0.32);
	c.rgb = mix(c.rgb, vec3(0.38, 0.70, 0.77), water * stroke * 0.55);
	COLOR = c;
}
