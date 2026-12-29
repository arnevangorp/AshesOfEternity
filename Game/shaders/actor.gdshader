shader_type canvas_item;
// Shared by the player and all enemies: white hit flash. And the small stars in the Cosmic Cloak: they are written as a code in its pictures
// (Tools/pixel_kit/build_cosmic.py), glow very softly and flicker once in a while.
uniform float flash : hint_range(0.0, 1.0) = 0.0;
uniform vec4 flash_color : source_color = vec4(1.0, 0.95, 0.96, 1.0);
uniform float stars = 0.0;
// how many pixels of the picture are under the lava, from the feet
uniform float sunk = 0.0;
varying float height;
void vertex() {
	height = -VERTEX.y;
}
void fragment() {
	if (stars > 0.5) {
		vec3 code = floor(texture(TEXTURE, UV).rgb * 255.0 + 0.5);
		bool middle = code.r == 250.0 && code.g == 244.0;
		bool arm = code.r == 61.0 && code.g == 43.0;
		if (middle || arm) {
			float n = code.b - (middle ? 200.0 : 120.0);
			float p = fract(TIME * (0.24 + 0.14 * fract(n * 0.37)) + n * 0.618);
			float light = clamp((1.0 - abs(p - 0.5) * 6.0) * 1.6, 0.0, 1.0);
			light *= 0.78 + 0.22 * sin(TIME * 26.0 + n * 2.0);
			vec3 dim = middle ? vec3(0.66, 0.58, 0.96) : vec3(0.24, 0.17, 0.50);
			vec3 full = middle ? vec3(1.0, 0.99, 0.94) : vec3(0.82, 0.74, 1.0);
			COLOR.rgb = mix(dim, full, light);
		}
	}
	COLOR.rgb = mix(COLOR.rgb, flash_color.rgb, flash);
	if (sunk > 0.0) {
		if (height < sunk) {
			discard;
		}
		COLOR.rgb = mix(COLOR.rgb, vec3(1.0, 0.62, 0.24), clamp(1.0 - (height - sunk) / 5.0, 0.0, 1.0) * 0.8);
	}
}
