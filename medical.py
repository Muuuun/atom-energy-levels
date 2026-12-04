"""Enriched stable isotopes that are the target material of a medical radionuclide (owner's request 2026-12-04, after ytterbium-176).

Rule for the list: the isotope gets its own page when an IAEA production manual names the ENRICHED isotope as the target of an
established route to a radionuclide in clinical use, and its element has more than one natural isotope. Sources used:
  TECDOC-1340  IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003)
  TRS-468      IAEA, Cyclotron Produced Radionuclides: Physical Characteristics and Production Methods, TRS 468 (2009)
  TRS-473      IAEA, Nuclear Data for the Production of Therapeutic Radionuclides, TRS 473 (2011)
  RRR-2        IAEA, Cyclotron Based Production of Technetium-99m, Radioisotopes and Radiopharmaceuticals Reports No. 2 (2017)
Left out on this rule: tellurium-130 (iodine-131 is made from natural tellurium or from fission), iridium-191 (natural iridium),
palladium-102 (palladium-103 comes from rhodium, which has one isotope), gadolinium-160 and zinc-70 (terbium-161 and copper-67 are
still emerging), radium-226 (natural radium is radium-226: the radium page already is that isotope).

Each entry: the radionuclide made, the reaction, what it is used for, and the source (citation and URL) of the route.
"""

TECDOC1340 = "https://www-pub.iaea.org/MTCD/Publications/PDF/te_1340_web.pdf"
TRS468 = "https://www-pub.iaea.org/MTCD/Publications/PDF/trs468_web.pdf"
TRS473 = "https://www-pub.iaea.org/MTCD/publications/PDF/trs473_web.pdf"
RRR2 = "https://www-pub.iaea.org/MTCD/Publications/PDF/P1743_web.pdf"

MEDICAL = {
    # ---- therapy (reactor production)
    "yb176": dict(product="lutetium-177", role="therapy",
                  route="<sup>176</sup>Yb(n,γ)<sup>177</sup>Yb → <sup>177</sup>Lu (no carrier added)",
                  use="radionuclide therapy",
                  src="IAEA, Nuclear Data for the Production of Therapeutic Radionuclides, Technical Reports Series No. 473 (2011), section 6.1",
                  url=TRS473),
    "lu176": dict(product="lutetium-177", role="therapy",
                  route="<sup>176</sup>Lu(n,γ)<sup>177</sup>Lu (carrier added)",
                  use="radionuclide therapy",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Lutetium-177 (enriched lutetium-176 targets)",
                  url=TECDOC1340),
    "sm152": dict(product="samarium-153", role="therapy",
                  route="<sup>152</sup>Sm(n,γ)<sup>153</sup>Sm",
                  use="pain palliation of bone metastases",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Samarium-153 (Sm<sub>2</sub>O<sub>3</sub> with more than 98 % <sup>152</sup>Sm)",
                  url=TECDOC1340),
    "re185": dict(product="rhenium-186", role="therapy",
                  route="<sup>185</sup>Re(n,γ)<sup>186</sup>Re",
                  use="treatment of metastatic bone pain",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Rhenium-186 (at least 94 % <sup>185</sup>Re); "
                      "use: IAEA Technical Reports Series No. 473 (2011), section 6.1",
                  url=TECDOC1340),
    "re187": dict(product="rhenium-188", role="therapy",
                  route="<sup>187</sup>Re(n,γ)<sup>188</sup>Re (the main route is the tungsten-188 generator, see tungsten-186)",
                  use="radionuclide therapy",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Rhenium-188 (enriched rhenium-187 targets)",
                  url=TECDOC1340),
    "w186": dict(product="rhenium-188 (through the tungsten-188 generator)", role="therapy",
                 route="<sup>186</sup>W(n,γ)<sup>187</sup>W(n,γ)<sup>188</sup>W → <sup>188</sup>Re",
                 use="radionuclide therapy",
                 src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Tungsten-188 (enriched tungsten-186 targets)",
                 url=TECDOC1340),
    "yb168": dict(product="ytterbium-169", role="therapy",
                  route="<sup>168</sup>Yb(n,γ)<sup>169</sup>Yb",
                  use="radionuclide therapy",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Ytterbium-169 (enriched <sup>168</sup>Yb<sub>2</sub>O<sub>3</sub> targets)",
                  url=TECDOC1340),
    "dy164": dict(product="holmium-166 (through dysprosium-166)", role="therapy",
                  route="<sup>164</sup>Dy(n,γ)<sup>165</sup>Dy(n,γ)<sup>166</sup>Dy → <sup>166</sup>Ho",
                  use="radionuclide therapy",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Dysprosium-166 (dysprosium oxide with more than 95 % <sup>164</sup>Dy)",
                  url=TECDOC1340),
    "xe124": dict(product="iodine-125 and iodine-123", role="therapy and diagnosis",
                  route="<sup>124</sup>Xe(n,γ)<sup>125</sup>Xe → <sup>125</sup>I in a reactor; <sup>124</sup>Xe(p,x)<sup>123</sup>Cs → <sup>123</sup>Xe → <sup>123</sup>I on a cyclotron",
                  use="brachytherapy (iodine-125) and diagnostic imaging (iodine-123)",
                  src="IAEA, Manual for Reactor Produced Radioisotopes, IAEA-TECDOC-1340 (2003), Iodine-125 (xenon enriched to more than 99 % <sup>124</sup>Xe); "
                      "IAEA Technical Reports Series No. 468 (2009), section 2.26 (iodine-123)",
                  url=TECDOC1340),
    # ---- diagnosis (cyclotron production)
    "o18": dict(product="fluorine-18", role="diagnosis",
                route="<sup>18</sup>O(p,n)<sup>18</sup>F in water enriched in <sup>18</sup>O",
                use="positron emission tomography",
                src="IAEA, Cyclotron Produced Radionuclides: Physical Characteristics and Production Methods, Technical Reports Series No. 468 (2009), section 2.18",
                url=TRS468),
    "ni64": dict(product="copper-64", role="diagnosis and therapy",
                 route="<sup>64</sup>Ni(p,n)<sup>64</sup>Cu",
                 use="positron emission tomography and radionuclide therapy",
                 src="IAEA, Cyclotron Produced Radionuclides, Technical Reports Series No. 468 (2009), section 2.16; IAEA Technical Reports Series No. 473 (2011), "
                     "Table 1.1 (the method of choice)",
                 url=TRS468),
    "zn68": dict(product="gallium-67", role="diagnosis",
                 route="<sup>68</sup>Zn(p,2n)<sup>67</sup>Ga",
                 use="single-photon imaging",
                 src="IAEA, Cyclotron Produced Radionuclides, Technical Reports Series No. 468 (2009), section 2.19",
                 url=TRS468),
    "cd112": dict(product="indium-111", role="diagnosis",
                  route="<sup>112</sup>Cd(p,2n)<sup>111</sup>In",
                  use="single-photon imaging",
                  src="IAEA, Cyclotron Produced Radionuclides, Technical Reports Series No. 468 (2009), section 2.22",
                  url=TRS468),
    "te124": dict(product="iodine-124 and iodine-123", role="diagnosis",
                  route="<sup>124</sup>Te(p,n)<sup>124</sup>I and <sup>124</sup>Te(p,2n)<sup>123</sup>I",
                  use="positron emission tomography (iodine-124) and single-photon imaging (iodine-123)",
                  src="IAEA, Cyclotron Produced Radionuclides, Technical Reports Series No. 468 (2009), sections 2.26 and 2.27",
                  url=TRS468),
    "tl203": dict(product="thallium-201", role="diagnosis",
                  route="<sup>203</sup>Tl(p,3n)<sup>201</sup>Pb → <sup>201</sup>Tl",
                  use="single-photon imaging",
                  src="IAEA, Cyclotron Produced Radionuclides, Technical Reports Series No. 468 (2009), section 2.40",
                  url=TRS468),
    "mo100": dict(product="technetium-99m", role="diagnosis",
                  route="<sup>100</sup>Mo(p,2n)<sup>99m</sup>Tc on a cyclotron",
                  use="single-photon imaging",
                  src="IAEA, Cyclotron Based Production of Technetium-99m, Radioisotopes and Radiopharmaceuticals Reports No. 2 (2017)",
                  url=RRR2),
}
