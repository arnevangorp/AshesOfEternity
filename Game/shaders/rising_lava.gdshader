shader_type canvas_item;
// The lava that follows you out of the mountain. `flow` holds for every spot how far it is from the door (in pixels, red = high part, green = low part,
// blue = rock). Everything nearer than `front` is under lava, with a ragged bright edge.
uniform sampler2D flow : filter_nearest;
uniform sampler2D tile : filter_nearest, repeat_enable;
uniform float front = 0.0;
uniform vec2 level_size = vec2(4560.0, 1640.0);

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

float cloud(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}

void fragment() {
	vec2 w = floor(UV * level_size / 2.0) * 2.0;
	vec4 f = texture(flow, UV);
	if (f.b > 0.5) {
		discard;
	}
	float d = floor(f.r * 255.0 + 0.5) * 256.0 + floor(f.g * 255.0 + 0.5);
	float plain = d;
	d += (cloud(w / 46.0) - 0.5) * 74.0 + (cloud(w / 13.0 + vec2(0.0, floor(TIME * 6.0) * 0.13)) - 0.5) * 22.0;
	float e = front - d;
	if (e < 0.0) {
		float g = 1.0 - (plain - front) / 90.0;                 // the light runs ahead of it
		if (g <= 0.0) {
			discard;
		}
		float dots = mod(floor(w.x / 2.0) + floor(w.y / 2.0), 2.0);
		COLOR = vec4(1.0, 0.45, 0.16, floor(g * 4.0 + dots * 0.6) / 4.0 * 0.34);
	} else {
		float creep = floor(TIME * 6.0) * 2.0;
		vec3 c = texture(tile, (w + vec2(creep * 0.5, creep)) / vec2(textureSize(tile, 0))).rgb;
		float v = cloud(vec2(w.x + creep, w.y - creep) / 34.0);
		c = mix(c, vec3(1.0, 0.84, 0.40), step(0.66, v) * 0.35);
		c = mix(c, vec3(0.62, 0.14, 0.16), step(v, 0.30) * 0.35);
		if (e < 9.0) {
			c = vec3(1.0, 0.94, 0.66);
		} else if (e < 24.0) {
			c = vec3(1.0, 0.71, 0.29);
		} else if (e < 34.0) {
			c = vec3(1.0, 0.48, 0.15);
		}
		COLOR = vec4(c, 1.0);
	}
}
