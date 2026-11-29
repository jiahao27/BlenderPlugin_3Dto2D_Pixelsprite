def output_size(settings):
    if settings.enable_pixel_bake and settings.pixel_canvas_preset != "CUSTOM":
        size = int(settings.pixel_canvas_preset)
        return size, size
    return settings.resolution_x, settings.resolution_y


def packs_normal_mask(settings):
    return settings.use_normal and settings.pack_mask_in_normal


def enabled_passes(settings):
    passes = []
    if settings.use_albedo:
        passes.append("ALBEDO")
    if settings.use_normal:
        passes.append("NORMAL")
    if settings.use_mask:
        passes.append("MASK")
    return passes
