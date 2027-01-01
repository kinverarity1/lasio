import numpy as np

from lasio.las_items import CurveItem, SectionItems


def test_missing_curve_with_text_reference():
    reference = CurveItem("FACIES", data=["sand", "shale"])
    curves = SectionItems([reference])
    missing = curves.get("GR", default="Gamma ray", add=True)
    assert curves["GR"] is missing
    assert missing.descr == "Gamma ray"
    assert missing.data.shape == reference.data.shape
    assert np.isnan(missing.data).all()
    np.testing.assert_array_equal(reference.data, ["sand", "shale"])


def test_missing_curve_with_empty_reference():
    curves = SectionItems([CurveItem("DEPTH", data=[])])
    assert curves.get("GR").data.shape == (0,)
    assert len(curves) == 1
