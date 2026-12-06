"""مولّد تلقائياً — مكتبة trollimage لـ APL.

مكتبة trollimage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trollimage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TROLLIMAGE_FUNCS = {
    "تروليماج_فيرسيون_جلب_فيرسيونس": "trollimage.version.get_versions",
    "تروليماج_كسريماج_XR_يماج": "trollimage.xrimage.XRImage",
    "تروليماج_كسريماج_XR_يماج_ابلي_بيل": "trollimage.xrimage.XRImage.apply_pil",
    "تروليماج_كسريماج_XR_يماج_باليتيز": "trollimage.xrimage.XRImage.palettize",
    "تروليماج_كسريماج_XR_يماج_بليند": "trollimage.xrimage.XRImage.blend",
    "تروليماج_كسريماج_XR_يماج_بيل_اري": "trollimage.xrimage.XRImage.pil_array",
    "تروليماج_كسريماج_XR_يماج_بيل_ساف": "trollimage.xrimage.XRImage.pil_save",
    "تروليماج_كسريماج_XR_يماج_بيل_يماج": "trollimage.xrimage.XRImage.pil_image",
    "تروليماج_كسريماج_XR_يماج_جاما": "trollimage.xrimage.XRImage.gamma",
    "تروليماج_كسريماج_XR_يماج_جلب_سكالينج_فروم_هيستوري": "trollimage.xrimage.XRImage.get_scaling_from_history",
    "تروليماج_كسريماج_XR_يماج_ريو_ساف": "trollimage.xrimage.XRImage.rio_save",
    "تروليماج_كسريماج_XR_يماج_ساف": "trollimage.xrimage.XRImage.save",
    "تروليماج_كسريماج_XR_يماج_ستاك": "trollimage.xrimage.XRImage.stack",
    "تروليماج_كسريماج_XR_يماج_ستريتش": "trollimage.xrimage.XRImage.stretch",
    "تروليماج_كسريماج_XR_يماج_ستريتش_لوجاريثميك": "trollimage.xrimage.XRImage.stretch_logarithmic",
    "تروليماج_كسريماج_XR_يماج_ستريتش_لينير": "trollimage.xrimage.XRImage.stretch_linear",
    "تروليماج_كسريماج_XR_يماج_ستريتش_هيست_يكواليز": "trollimage.xrimage.XRImage.stretch_hist_equalize",
    "تروليماج_كسريماج_XR_يماج_ستريتش_ويبير_فيتشنير": "trollimage.xrimage.XRImage.stretch_weber_fechner",
    "تروليماج_كسريماج_XR_يماج_شو": "trollimage.xrimage.XRImage.show",
    "تروليماج_كسريماج_XR_يماج_فينال_نمط": "trollimage.xrimage.XRImage.final_mode",
    "تروليماج_كسريماج_XR_يماج_فيناليز": "trollimage.xrimage.XRImage.finalize",
    "تروليماج_كسريماج_XR_يماج_كرود_ستريتش": "trollimage.xrimage.XRImage.crude_stretch",
    "تروليماج_كسريماج_XR_يماج_كسريفي_توبليس": "trollimage.xrimage.XRImage.xrify_tuples",
    "تروليماج_كسريماج_XR_يماج_كولوريز": "trollimage.xrimage.XRImage.colorize",
    "تروليماج_كسريماج_XR_يماج_كونفيرت": "trollimage.xrimage.XRImage.convert",
    "تروليماج_كسريماج_XR_يماج_ميرج": "trollimage.xrimage.XRImage.merge",
    "تروليماج_كسريماج_XR_يماج_ينفيرت": "trollimage.xrimage.XRImage.invert",
    "تروليماج_كسريماج_كسول_بيل_ساف": "trollimage.xrimage.lazy_pil_save",
    "تروليماج_كسريماج_كومبين_سكاليس_وفسيتس": "trollimage.xrimage.combine_scales_offsets",
    "تروليماج_كسريماج_ينفيرت_سكال_وفسيت": "trollimage.xrimage.invert_scale_offset",
    "تروليماج_كولورماب_باليتيبار": "trollimage.colormap.palettebar",
    "تروليماج_كولورماب_باليتيز": "trollimage.colormap.palettize",
    "تروليماج_كولورماب_كان_بي_بلوك_مابيد": "trollimage.colormap.can_be_block_mapped",
    "تروليماج_كولورماب_كولوربار": "trollimage.colormap.colorbar",
    "تروليماج_كولورماب_كولورماب": "trollimage.colormap.Colormap",
    "تروليماج_كولورماب_كولورماب_إلى_رجب": "trollimage.colormap.Colormap.to_rgb",
    "تروليماج_كولورماب_كولورماب_إلى_رجبا": "trollimage.colormap.Colormap.to_rgba",
    "تروليماج_كولورماب_كولورماب_إلى_ريو": "trollimage.colormap.Colormap.to_rio",
    "تروليماج_كولورماب_كولورماب_إلى_كسف": "trollimage.colormap.Colormap.to_csv",
    "تروليماج_كولورماب_كولورماب_اعكس": "trollimage.colormap.Colormap.reverse",
    "تروليماج_كولورماب_كولورماب_باليتيز": "trollimage.colormap.Colormap.palettize",
    "تروليماج_كولورماب_كولورماب_ضبط_الفا_مدى": "trollimage.colormap.Colormap.set_alpha_range",
    "تروليماج_كولورماب_كولورماب_ضبط_مدى": "trollimage.colormap.Colormap.set_range",
    "تروليماج_كولورماب_كولورماب_فروم_اري_ويث_ميتاداتا": "trollimage.colormap.Colormap.from_array_with_metadata",
    "تروليماج_كولورماب_كولورماب_فروم_اسم": "trollimage.colormap.Colormap.from_name",
    "تروليماج_كولورماب_كولورماب_فروم_تسلسل_من_كولورس": "trollimage.colormap.Colormap.from_sequence_of_colors",
    "تروليماج_كولورماب_كولورماب_فروم_كسف": "trollimage.colormap.Colormap.from_csv",
    "تروليماج_كولورماب_كولورماب_فروم_ملف": "trollimage.colormap.Colormap.from_file",
    "تروليماج_كولورماب_كولورماب_فروم_نب": "trollimage.colormap.Colormap.from_np",
    "تروليماج_كولورماب_كولورماب_فروم_نداري": "trollimage.colormap.Colormap.from_ndarray",
    "تروليماج_كولورماب_كولورماب_فروم_نص": "trollimage.colormap.Colormap.from_string",
    "تروليماج_كولورماب_كولورماب_كولوريز": "trollimage.colormap.Colormap.colorize",
    "تروليماج_كولورماب_كولوريز": "trollimage.colormap.colorize",
    "تروليماج_وتيليتيس_بيليماج_2_تروليماج": "trollimage.utilities.pilimage2trollimage",
    "تروليماج_وتيليتيس_كماب_فروم_نص": "trollimage.utilities.cmap_from_text",
    "تروليماج_يماج_تشيك_يماج_فورمات": "trollimage.image.check_image_format",
    "تروليماج_يماج_رجب_2_يكبكر": "trollimage.image.rgb2ycbcr",
    "تروليماج_يماج_ونكنون_يماج_فورمات": "trollimage.image.UnknownImageFormat",
    "تروليماج_يماج_يكبكر_2_رجب": "trollimage.image.ycbcr2rgb",
    "تروليماج_يماج_يماج": "trollimage.image.Image",
    "تروليماج_يماج_يماج_باليتيز": "trollimage.image.Image.palettize",
    "تروليماج_يماج_يماج_بليند": "trollimage.image.Image.blend",
    "تروليماج_يماج_يماج_بوتالفا": "trollimage.image.Image.putalpha",
    "تروليماج_يماج_يماج_بيل_ساف": "trollimage.image.Image.pil_save",
    "تروليماج_يماج_يماج_بيل_يماج": "trollimage.image.Image.pil_image",
    "تروليماج_يماج_يماج_جاما": "trollimage.image.Image.gamma",
    "تروليماج_يماج_يماج_ريبلاك_لومينانك": "trollimage.image.Image.replace_luminance",
    "تروليماج_يماج_يماج_ريسيز": "trollimage.image.Image.resize",
    "تروليماج_يماج_يماج_ساف": "trollimage.image.Image.save",
    "تروليماج_يماج_يماج_ستريتش": "trollimage.image.Image.stretch",
    "تروليماج_يماج_يماج_ستريتش_لوجاريثميك": "trollimage.image.Image.stretch_logarithmic",
    "تروليماج_يماج_يماج_ستريتش_لينير": "trollimage.image.Image.stretch_linear",
    "تروليماج_يماج_يماج_ستريتش_هيست_يكواليز": "trollimage.image.Image.stretch_hist_equalize",
    "تروليماج_يماج_يماج_شو": "trollimage.image.Image.show",
    "تروليماج_يماج_يماج_كرود_ستريتش": "trollimage.image.Image.crude_stretch",
    "تروليماج_يماج_يماج_كليب": "trollimage.image.Image.clip",
    "تروليماج_يماج_يماج_كولوريز": "trollimage.image.Image.colorize",
    "تروليماج_يماج_يماج_كونفيرت": "trollimage.image.Image.convert",
    "تروليماج_يماج_يماج_ميرج": "trollimage.image.Image.merge",
    "تروليماج_يماج_يماج_هل_يمبتي": "trollimage.image.Image.is_empty",
    "تروليماج_يماج_يماج_ينفيرت": "trollimage.image.Image.invert",
    "تروليماج_يماج_يماج_ينهانك": "trollimage.image.Image.enhance",
    "تروليماج_يماج_ينسور_دير": "trollimage.image.ensure_dir",
}

TROLLIMAGE_CONSTS = {
}

IMPORT_MODULES = ['trollimage', 'trollimage.colormap', 'trollimage.image', 'trollimage.utilities', 'trollimage.version', 'trollimage.xrimage']
IMPORT_CHECK = r"(?<![\w.])(?:trollimage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TROLLIMAGE_HELP = [
    "# trollimage - مكتبة trollimage للغة APL",
]

_TROLLIMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trollimage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TROLLIMAGE_CONSTS:
        return TROLLIMAGE_CONSTS[word]
    if word in TROLLIMAGE_FUNCS:
        return TROLLIMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TROLLIMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TROLLIMAGE_TOKEN.sub(_trollimage_replace, text)
