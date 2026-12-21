// WishEngine Open Seed Example: Energy-Conserving Shading Reference (GLSL 300 es, MIT)
// Public textbook single-pass albedo + specular energy conservation clamp (<= 1.0).

#version 300 es
precision highp float;

vec3 energy_conserving_shade(vec3 albedo, vec3 specular) {
    vec3 clamped_a = clamp(albedo, vec3(0.0), vec3(1.0));
    vec3 clamped_s = clamp(specular, vec3(0.0), vec3(1.0));
    return min(vec3(1.0), clamped_a + clamped_s);
}

vec3 wish_jade_reference(vec3 raw_albedo, vec3 raw_specular, float fresnel_weight) {
    float f = clamp(fresnel_weight, 0.0, 1.0);
    return energy_conserving_shade(raw_albedo * (1.0 - f), raw_specular * f);
}
