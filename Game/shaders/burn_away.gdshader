shader_type canvas_item;
// A picture turns to ash: blocky holes eat it up, with a glowing rim. progress 0 = whole, 1 = gone.

uniform float progress : hint_range(0.0, 1.0) = 0.0;
uniform vec3 ember : source_color = vec3(1.0, 0.62, 0.28);
uniform float lift = 0.35;          // how much the fire climbs from below

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(41.3, 289.1))) * 45758.5453);
}

float noise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	if (progress > 0.0) {
		vec2 px = floor(UV / TEXTURE_PIXEL_SIZE / 2.0);
		float n = noise(px / 26.0) * 0.55 + noise(px / 9.0) * 0.3 + noise(px / 2.5) * 0.15;
		n = mix(n, 1.0 - UV.y, lift);
		float edge = n - (progress * 1.16 - 0.08);
		if (edge < 0.0) {
			c.a = 0.0;
		} else if (edge < 0.012) {
			c.rgb = vec3(1.0, 0.96, 0.84);
		} else if (edge < 0.035) {
			c.rgb = ember;
		} else if (edge < 0.075) {
			c.rgb = mix(ember * 0.35, c.rgb * 0.4, 0.5);
		}
	}
	COLOR = c;
}
