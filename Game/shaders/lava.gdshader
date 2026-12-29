shader_type canvas_item;
// Lava tiles that glow and creep: slow light and dark patches drift downhill in the same big pixels as the art. Rock and rims stay as they are.

varying vec2 world;

float hash(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

float cloud(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
}

void vertex() {
	world = VERTEX;
}

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	vec2 p = floor(world / 2.0);
	float creep = floor(TIME * 5.0);
	float v = cloud(vec2(p.x + 4.0 * sin(p.y * 0.05), p.y - creep) / vec2(15.0, 21.0)) * 0.65 + cloud(vec2(p.x + floor(creep * 0.5), p.y - creep * 1.4) / 7.0) * 0.35;
	v += (mod(p.x + p.y, 2.0) - 0.5) * 0.06;
	float lava = step(0.62, c.r) * step(c.b, 0.52) * step(0.28, c.r - c.b);
	vec3 hot = mix(c.rgb, vec3(1.0, 0.86, 0.42), 0.34);
	vec3 cool = mix(c.rgb, vec3(0.66, 0.16, 0.16), 0.34);
	c.rgb = mix(c.rgb, hot, lava * step(0.62, v));
	c.rgb = mix(c.rgb, cool, lava * step(v, 0.36));
	COLOR = c;
}
