shader_type canvas_item;
// The painted ground of the third island. Where the mask is white there is water: it breathes a little, and short strokes of light drift over it.

uniform sampler2D mask : filter_nearest;
varying vec2 world;

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

void vertex() {
	world = VERTEX;
}

void fragment() {
	float wet = step(0.5, texture(mask, UV).r);
	vec2 px = TEXTURE_PIXEL_SIZE;
	vec2 p = floor(world);
	float t = floor(TIME * 6.0) / 6.0;
	vec2 move = vec2(floor(sin(p.y * 0.19 + t * 1.3) * 1.4 + 0.5), floor(sin(p.x * 0.11 + t * 0.9) * 1.2 + 0.5)) * wet;
	move *= step(0.5, texture(mask, UV + move * px).r);
	vec4 c = texture(TEXTURE, UV + move * px);
	float s = floor(TIME * 7.0);
	vec2 flow = vec2(p.x - floor(p.y * 0.4) - s * 0.5, p.y - floor(s * 0.35));
	vec2 cell = floor(flow / vec2(15.0, 11.0));
	vec2 at = flow - cell * vec2(15.0, 11.0);
	float r = hash(cell);
	float stroke = step(0.80, r) * step(abs(at.y - floor(r * 40.0 - 31.0)), 0.5) * step(at.x, 3.0 + floor(r * 7.0));
	c.rgb = mix(c.rgb, vec3(0.42, 0.86, 0.84), wet * stroke * 0.34);
	COLOR = c;
}
