"""مولّد تلقائياً — مكتبة regions لـ APL.

مكتبة regions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية regions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REGIONS_FUNCS = {
    "ريجيونس_شابيس_انولوس_اسيميتريك_انولوس_بيكسيل_ريجيون": "regions.shapes.annulus.AsymmetricAnnulusPixelRegion",
    "ريجيونس_شابيس_انولوس_اسيميتريك_انولوس_بيكسيل_ريجيون_إلى_سكي_ارجس": "regions.shapes.annulus.AsymmetricAnnulusPixelRegion.to_sky_args",
    "ريجيونس_شابيس_انولوس_اسيميتريك_انولوس_سكي_ريجيون": "regions.shapes.annulus.AsymmetricAnnulusSkyRegion",
    "ريجيونس_شابيس_انولوس_اسيميتريك_انولوس_سكي_ريجيون_إلى_بيكسيل_ارجس": "regions.shapes.annulus.AsymmetricAnnulusSkyRegion.to_pixel_args",
    "ريجيونس_شابيس_انولوس_انولوس_بيكسيل_ريجيون": "regions.shapes.annulus.AnnulusPixelRegion",
    "ريجيونس_شابيس_انولوس_انولوس_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.annulus.AnnulusPixelRegion.to_mask",
    "ريجيونس_شابيس_انولوس_انولوس_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.annulus.AnnulusPixelRegion.as_artist",
    "ريجيونس_شابيس_انولوس_انولوس_بيكسيل_ريجيون_دوّر": "regions.shapes.annulus.AnnulusPixelRegion.rotate",
    "ريجيونس_شابيس_انولوس_انولوس_بيكسيل_ريجيون_كوفيرس": "regions.shapes.annulus.AnnulusPixelRegion.covers",
    "ريجيونس_شابيس_انولوس_انولوس_بيكسيل_ريجيون_يحتوي": "regions.shapes.annulus.AnnulusPixelRegion.contains",
    "ريجيونس_شابيس_انولوس_انولوس_سفيريكال_سكي_ريجيون": "regions.shapes.annulus.AnnulusSphericalSkyRegion",
    "ريجيونس_شابيس_انولوس_انولوس_سفيريكال_سكي_ريجيون_كوفيرس": "regions.shapes.annulus.AnnulusSphericalSkyRegion.covers",
    "ريجيونس_شابيس_انولوس_انولوس_سفيريكال_سكي_ريجيون_يحتوي": "regions.shapes.annulus.AnnulusSphericalSkyRegion.contains",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_بيكسيل_ريجيون": "regions.shapes.annulus.RectangleAnnulusPixelRegion",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.annulus.RectangleAnnulusPixelRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.annulus.RectangleAnnulusPixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.annulus.RectangleAnnulusPixelRegion.to_sky",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_بيكسيل_ريجيون_إلى_سكي_ارجس": "regions.shapes.annulus.RectangleAnnulusPixelRegion.to_sky_args",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_سكي_ريجيون": "regions.shapes.annulus.RectangleAnnulusSkyRegion",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_سكي_ريجيون_إلى_بوليجون": "regions.shapes.annulus.RectangleAnnulusSkyRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.annulus.RectangleAnnulusSkyRegion.to_pixel",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_سكي_ريجيون_إلى_بيكسيل_ارجس": "regions.shapes.annulus.RectangleAnnulusSkyRegion.to_pixel_args",
    "ريجيونس_شابيس_انولوس_ريكتانجل_انولوس_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.annulus.RectangleAnnulusSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_بيكسيل_ريجيون": "regions.shapes.annulus.CircleAnnulusPixelRegion",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.annulus.CircleAnnulusPixelRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.annulus.CircleAnnulusPixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.annulus.CircleAnnulusPixelRegion.to_sky",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سفيريكال_سكي_ريجيون": "regions.shapes.annulus.CircleAnnulusSphericalSkyRegion",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سفيريكال_سكي_ريجيون_إلى_بوليجون": "regions.shapes.annulus.CircleAnnulusSphericalSkyRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سفيريكال_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.annulus.CircleAnnulusSphericalSkyRegion.to_pixel",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سفيريكال_سكي_ريجيون_إلى_سكي": "regions.shapes.annulus.CircleAnnulusSphericalSkyRegion.to_sky",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سفيريكال_سكي_ريجيون_ترانسفورم_إلى": "regions.shapes.annulus.CircleAnnulusSphericalSkyRegion.transform_to",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سفيريكال_سكي_ريجيون_ديسكريتيز_باونداري": "regions.shapes.annulus.CircleAnnulusSphericalSkyRegion.discretize_boundary",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سكي_ريجيون": "regions.shapes.annulus.CircleAnnulusSkyRegion",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سكي_ريجيون_إلى_بوليجون": "regions.shapes.annulus.CircleAnnulusSkyRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.annulus.CircleAnnulusSkyRegion.to_pixel",
    "ريجيونس_شابيس_انولوس_سيركل_انولوس_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.annulus.CircleAnnulusSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_بيكسيل_ريجيون": "regions.shapes.annulus.EllipseAnnulusPixelRegion",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.annulus.EllipseAnnulusPixelRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.annulus.EllipseAnnulusPixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.annulus.EllipseAnnulusPixelRegion.to_sky",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_سكي_ريجيون": "regions.shapes.annulus.EllipseAnnulusSkyRegion",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_سكي_ريجيون_إلى_بوليجون": "regions.shapes.annulus.EllipseAnnulusSkyRegion.to_polygon",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.annulus.EllipseAnnulusSkyRegion.to_pixel",
    "ريجيونس_شابيس_انولوس_يليبس_انولوس_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.annulus.EllipseAnnulusSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون": "regions.shapes.polygon.PolygonPixelRegion",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.polygon.PolygonPixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.polygon.PolygonPixelRegion.to_sky",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.polygon.PolygonPixelRegion.to_mask",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.polygon.PolygonPixelRegion.as_artist",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_دوّر": "regions.shapes.polygon.PolygonPixelRegion.rotate",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_كوفيرس": "regions.shapes.polygon.PolygonPixelRegion.covers",
    "ريجيونس_شابيس_بوليجون_بوليجون_بيكسيل_ريجيون_يحتوي": "regions.shapes.polygon.PolygonPixelRegion.contains",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون": "regions.shapes.polygon.PolygonSphericalSkyRegion",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.polygon.PolygonSphericalSkyRegion.to_pixel",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون_إلى_سكي": "regions.shapes.polygon.PolygonSphericalSkyRegion.to_sky",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون_ترانسفورم_إلى": "regions.shapes.polygon.PolygonSphericalSkyRegion.transform_to",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون_ديسكريتيز_باونداري": "regions.shapes.polygon.PolygonSphericalSkyRegion.discretize_boundary",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون_كوفيرس": "regions.shapes.polygon.PolygonSphericalSkyRegion.covers",
    "ريجيونس_شابيس_بوليجون_بوليجون_سفيريكال_سكي_ريجيون_يحتوي": "regions.shapes.polygon.PolygonSphericalSkyRegion.contains",
    "ريجيونس_شابيس_بوليجون_بوليجون_سكي_ريجيون": "regions.shapes.polygon.PolygonSkyRegion",
    "ريجيونس_شابيس_بوليجون_بوليجون_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.polygon.PolygonSkyRegion.to_pixel",
    "ريجيونس_شابيس_بوليجون_بوليجون_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.polygon.PolygonSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_بوليجون_ريجولار_بوليجون_بيكسيل_ريجيون": "regions.shapes.polygon.RegularPolygonPixelRegion",
    "ريجيونس_شابيس_بوليجون_ريجولار_بوليجون_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.polygon.RegularPolygonPixelRegion.to_polygon",
    "ريجيونس_شابيس_بوليجون_ريجولار_بوليجون_بيكسيل_ريجيون_دوّر": "regions.shapes.polygon.RegularPolygonPixelRegion.rotate",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون": "regions.shapes.point.PointPixelRegion",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.point.PointPixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.point.PointPixelRegion.to_sky",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.point.PointPixelRegion.to_mask",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.point.PointPixelRegion.as_artist",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_دوّر": "regions.shapes.point.PointPixelRegion.rotate",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_كوفيرس": "regions.shapes.point.PointPixelRegion.covers",
    "ريجيونس_شابيس_بوينت_بوينت_بيكسيل_ريجيون_يحتوي": "regions.shapes.point.PointPixelRegion.contains",
    "ريجيونس_شابيس_بوينت_بوينت_سكي_ريجيون": "regions.shapes.point.PointSkyRegion",
    "ريجيونس_شابيس_بوينت_بوينت_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.point.PointSkyRegion.to_pixel",
    "ريجيونس_شابيس_بوينت_بوينت_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.point.PointSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_بوينت_بوينت_سكي_ريجيون_كوفيرس": "regions.shapes.point.PointSkyRegion.covers",
    "ريجيونس_شابيس_بوينت_بوينت_سكي_ريجيون_يحتوي": "regions.shapes.point.PointSkyRegion.contains",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون": "regions.shapes.rectangle.RectanglePixelRegion",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.rectangle.RectanglePixelRegion.to_polygon",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.rectangle.RectanglePixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.rectangle.RectanglePixelRegion.to_sky",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.rectangle.RectanglePixelRegion.to_mask",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.rectangle.RectanglePixelRegion.as_artist",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_اس_مبل_سيليكتور": "regions.shapes.rectangle.RectanglePixelRegion.as_mpl_selector",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_دوّر": "regions.shapes.rectangle.RectanglePixelRegion.rotate",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_كوفيرس": "regions.shapes.rectangle.RectanglePixelRegion.covers",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_بيكسيل_ريجيون_يحتوي": "regions.shapes.rectangle.RectanglePixelRegion.contains",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_سكي_ريجيون": "regions.shapes.rectangle.RectangleSkyRegion",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_سكي_ريجيون_إلى_بوليجون": "regions.shapes.rectangle.RectangleSkyRegion.to_polygon",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.rectangle.RectangleSkyRegion.to_pixel",
    "ريجيونس_شابيس_ريكتانجل_ريكتانجل_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.rectangle.RectangleSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون": "regions.shapes.line.LinePixelRegion",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.line.LinePixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.line.LinePixelRegion.to_sky",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.line.LinePixelRegion.to_mask",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.line.LinePixelRegion.as_artist",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_دوّر": "regions.shapes.line.LinePixelRegion.rotate",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_كوفيرس": "regions.shapes.line.LinePixelRegion.covers",
    "ريجيونس_شابيس_سطر_سطر_بيكسيل_ريجيون_يحتوي": "regions.shapes.line.LinePixelRegion.contains",
    "ريجيونس_شابيس_سطر_سطر_سكي_ريجيون": "regions.shapes.line.LineSkyRegion",
    "ريجيونس_شابيس_سطر_سطر_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.line.LineSkyRegion.to_pixel",
    "ريجيونس_شابيس_سطر_سطر_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.line.LineSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_سطر_سطر_سكي_ريجيون_كوفيرس": "regions.shapes.line.LineSkyRegion.covers",
    "ريجيونس_شابيس_سطر_سطر_سكي_ريجيون_يحتوي": "regions.shapes.line.LineSkyRegion.contains",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون": "regions.shapes.circle.CirclePixelRegion",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.circle.CirclePixelRegion.to_polygon",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.circle.CirclePixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.circle.CirclePixelRegion.to_sky",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.circle.CirclePixelRegion.to_mask",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.circle.CirclePixelRegion.as_artist",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_دوّر": "regions.shapes.circle.CirclePixelRegion.rotate",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_كوفيرس": "regions.shapes.circle.CirclePixelRegion.covers",
    "ريجيونس_شابيس_سيركل_سيركل_بيكسيل_ريجيون_يحتوي": "regions.shapes.circle.CirclePixelRegion.contains",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون": "regions.shapes.circle.CircleSphericalSkyRegion",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_إلى_بوليجون": "regions.shapes.circle.CircleSphericalSkyRegion.to_polygon",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.circle.CircleSphericalSkyRegion.to_pixel",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_إلى_سكي": "regions.shapes.circle.CircleSphericalSkyRegion.to_sky",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_ترانسفورم_إلى": "regions.shapes.circle.CircleSphericalSkyRegion.transform_to",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_ديسكريتيز_باونداري": "regions.shapes.circle.CircleSphericalSkyRegion.discretize_boundary",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_كوفيرس": "regions.shapes.circle.CircleSphericalSkyRegion.covers",
    "ريجيونس_شابيس_سيركل_سيركل_سفيريكال_سكي_ريجيون_يحتوي": "regions.shapes.circle.CircleSphericalSkyRegion.contains",
    "ريجيونس_شابيس_سيركل_سيركل_سكي_ريجيون": "regions.shapes.circle.CircleSkyRegion",
    "ريجيونس_شابيس_سيركل_سيركل_سكي_ريجيون_إلى_بوليجون": "regions.shapes.circle.CircleSkyRegion.to_polygon",
    "ريجيونس_شابيس_سيركل_سيركل_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.circle.CircleSkyRegion.to_pixel",
    "ريجيونس_شابيس_سيركل_سيركل_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.circle.CircleSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون": "regions.shapes.whole_sky.WholeSphericalSkyRegion",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.whole_sky.WholeSphericalSkyRegion.to_pixel",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون_إلى_سكي": "regions.shapes.whole_sky.WholeSphericalSkyRegion.to_sky",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون_ترانسفورم_إلى": "regions.shapes.whole_sky.WholeSphericalSkyRegion.transform_to",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون_ديسكريتيز_باونداري": "regions.shapes.whole_sky.WholeSphericalSkyRegion.discretize_boundary",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون_كوفيرس": "regions.shapes.whole_sky.WholeSphericalSkyRegion.covers",
    "ريجيونس_شابيس_كامل_سكي_كامل_سفيريكال_سكي_ريجيون_يحتوي": "regions.shapes.whole_sky.WholeSphericalSkyRegion.contains",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون": "regions.shapes.lune.LuneSphericalSkyRegion",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_إلى_بوليجون": "regions.shapes.lune.LuneSphericalSkyRegion.to_polygon",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.lune.LuneSphericalSkyRegion.to_pixel",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_إلى_سكي": "regions.shapes.lune.LuneSphericalSkyRegion.to_sky",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_ترانسفورم_إلى": "regions.shapes.lune.LuneSphericalSkyRegion.transform_to",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_ديسكريتيز_باونداري": "regions.shapes.lune.LuneSphericalSkyRegion.discretize_boundary",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_كوفيرس": "regions.shapes.lune.LuneSphericalSkyRegion.covers",
    "ريجيونس_شابيس_لون_لون_سفيريكال_سكي_ريجيون_يحتوي": "regions.shapes.lune.LuneSphericalSkyRegion.contains",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون": "regions.shapes.range.RangeSphericalSkyRegion",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_إلى_بوليجون": "regions.shapes.range.RangeSphericalSkyRegion.to_polygon",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.range.RangeSphericalSkyRegion.to_pixel",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_إلى_سكي": "regions.shapes.range.RangeSphericalSkyRegion.to_sky",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_ترانسفورم_إلى": "regions.shapes.range.RangeSphericalSkyRegion.transform_to",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_ديسكريتيز_باونداري": "regions.shapes.range.RangeSphericalSkyRegion.discretize_boundary",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_كوفيرس": "regions.shapes.range.RangeSphericalSkyRegion.covers",
    "ريجيونس_شابيس_مدى_مدى_سفيريكال_سكي_ريجيون_يحتوي": "regions.shapes.range.RangeSphericalSkyRegion.contains",
    "ريجيونس_شابيس_نص_نص_بيكسيل_ريجيون": "regions.shapes.text.TextPixelRegion",
    "ريجيونس_شابيس_نص_نص_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.text.TextPixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_نص_نص_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.text.TextPixelRegion.to_sky",
    "ريجيونس_شابيس_نص_نص_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.text.TextPixelRegion.as_artist",
    "ريجيونس_شابيس_نص_نص_سكي_ريجيون": "regions.shapes.text.TextSkyRegion",
    "ريجيونس_شابيس_نص_نص_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.text.TextSkyRegion.to_pixel",
    "ريجيونس_شابيس_نص_نص_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.text.TextSkyRegion.to_spherical_sky",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون": "regions.shapes.ellipse.EllipsePixelRegion",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_إلى_بوليجون": "regions.shapes.ellipse.EllipsePixelRegion.to_polygon",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.ellipse.EllipsePixelRegion.to_spherical_sky",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_إلى_سكي": "regions.shapes.ellipse.EllipsePixelRegion.to_sky",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_إلى_ماسك": "regions.shapes.ellipse.EllipsePixelRegion.to_mask",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_اس_ارتيست": "regions.shapes.ellipse.EllipsePixelRegion.as_artist",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_اس_مبل_سيليكتور": "regions.shapes.ellipse.EllipsePixelRegion.as_mpl_selector",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_دوّر": "regions.shapes.ellipse.EllipsePixelRegion.rotate",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_كوفيرس": "regions.shapes.ellipse.EllipsePixelRegion.covers",
    "ريجيونس_شابيس_يليبس_يليبس_بيكسيل_ريجيون_يحتوي": "regions.shapes.ellipse.EllipsePixelRegion.contains",
    "ريجيونس_شابيس_يليبس_يليبس_سكي_ريجيون": "regions.shapes.ellipse.EllipseSkyRegion",
    "ريجيونس_شابيس_يليبس_يليبس_سكي_ريجيون_إلى_بوليجون": "regions.shapes.ellipse.EllipseSkyRegion.to_polygon",
    "ريجيونس_شابيس_يليبس_يليبس_سكي_ريجيون_إلى_بيكسيل": "regions.shapes.ellipse.EllipseSkyRegion.to_pixel",
    "ريجيونس_شابيس_يليبس_يليبس_سكي_ريجيون_إلى_سفيريكال_سكي": "regions.shapes.ellipse.EllipseSkyRegion.to_spherical_sky",
    "ريجيونس_يو_دس_9_كور_DS_9_بارسير_خطأ": "regions.io.ds9.core.DS9ParserError",
    "ريجيونس_يو_دس_9_كور_ماك_بوليجون_تيمبلات": "regions.io.ds9.core.make_polygon_template",
    "ريجيونس_يو_دس_9_كور_ماك_ريجيون_تيمبلات": "regions.io.ds9.core.make_region_template",
    "ريجيونس_يو_دس_9_كونيكت_هل_دس_9": "regions.io.ds9.connect.is_ds9",
    "ريجيونس_يو_فيتس_اقرأ_بارس_تابل": "regions.io.fits.read.parse_table",
    "ريجيونس_يو_فيتس_اقرأ_بارس_رو": "regions.io.fits.read.parse_row",
    "ريجيونس_يو_فيتس_اقرأ_جلب_شاب": "regions.io.fits.read.get_shape",
    "ريجيونس_يو_فيتس_اقرأ_جلب_شاب_بارامس": "regions.io.fits.read.get_shape_params",
    "ريجيونس_يو_فيتس_اقرأ_جلب_كولومن_قيم": "regions.io.fits.read.get_column_values",
    "ريجيونس_يو_فيتس_كور_FITS_بارسير_خطأ": "regions.io.fits.core.FITSParserError",
    "ريجيونس_يو_فيتس_كونيكت_هل_فيتس": "regions.io.fits.connect.is_fits",
    "ريجيونس_يو_كرتف_كور_CRTF_ريجيون_بارسير_خطأ": "regions.io.crtf.core.CRTFRegionParserError",
    "ريجيونس_يو_كرتف_كور_CRTF_ريجيون_بارسير_وارنينج": "regions.io.crtf.core.CRTFRegionParserWarning",
    "ريجيونس_يو_كرتف_كونيكت_هل_كرتف": "regions.io.crtf.connect.is_crtf",
    "ريجيونس_يو_كرتف_يو_كور_ريجيون_كونفيرسيون_خطأ": "regions.io.crtf.io_core.RegionConversionError",
}

REGIONS_CONSTS = {
    "ريجيونس_يو_دس_9_كور_HAS_ماتبلوتليب": "regions.io.ds9.core.HAS_MATPLOTLIB",
}

IMPORT_MODULES = ['regions', 'regions.core.attributes', 'regions.core.bounding_box', 'regions.core.compound', 'regions.core.core', 'regions.core.mask', 'regions.core.metadata', 'regions.core.pixcoord', 'regions.core.regions', 'regions.core.registry', 'regions.io.crtf.connect', 'regions.io.crtf.core', 'regions.io.crtf.io_core', 'regions.io.ds9.connect', 'regions.io.ds9.core', 'regions.io.fits.connect', 'regions.io.fits.core', 'regions.io.fits.read', 'regions.shapes.annulus', 'regions.shapes.circle', 'regions.shapes.ellipse', 'regions.shapes.line', 'regions.shapes.lune', 'regions.shapes.point', 'regions.shapes.polygon', 'regions.shapes.range', 'regions.shapes.rectangle', 'regions.shapes.text', 'regions.shapes.whole_sky']
IMPORT_CHECK = r"(?<![\w.])(?:regions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REGIONS_HELP = [
    "# regions - مكتبة regions للغة APL",
]

_REGIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _regions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REGIONS_CONSTS:
        return REGIONS_CONSTS[word]
    if word in REGIONS_FUNCS:
        return REGIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REGIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REGIONS_TOKEN.sub(_regions_replace, text)
