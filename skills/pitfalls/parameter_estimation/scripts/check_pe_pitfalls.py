"""Spring the traps in prior_dominated_posterior.md and
waveform_systematics_as_parameter_bias.md.

Run: python check_pe_pitfalls.py
Requires: numpy
"""

import numpy as np
from _harness import run


def posterior_width(likelihood, prior):
    return 1.0/np.sqrt(1.0/likelihood**2 + 1.0/prior**2)


def check_a_narrow_posterior_can_be_a_narrow_prior():
    """The headline: 0.0995 wide, and the data narrowed the prior by 0.5 percent."""
    width = posterior_width(1.0, 0.1)
    assert abs(width - 0.0995) < 1e-3, width
    assert abs(0.1/width - 1.005) < 0.005
    # the same likelihood with a wide prior does all the work
    wide = posterior_width(1.0, 10.0)
    assert abs(10.0/wide - 10.05) < 0.05
    # and the two posteriors differ by ten while the likelihood is identical
    assert abs(wide/width - 10.0) < 0.1


def check_the_width_alone_cannot_distinguish_the_two_cases():
    """A genuine measurement and a prior can produce the same posterior width, which
    is why the width is not the diagnostic.  Constructed explicitly."""
    prior_dominated = posterior_width(1.0, 0.1)
    # a likelihood narrow enough to give the same width under a wide prior
    genuine = posterior_width(0.09999, 10.0)
    assert abs(prior_dominated - genuine) < 5e-3, (prior_dominated, genuine)
    # identical widths, opposite information content
    assert (0.1/prior_dominated) < 1.02
    assert (10.0/genuine) > 90.0


def check_bias_in_sigma_grows_linearly_with_snr():
    """1 sigma at 25 becomes 40 sigma at 1000, with the model unchanged."""
    def bias_in_sigma(snr, sources=1, reference=25.0):
        return (snr/reference)*np.sqrt(sources)
    assert abs(bias_in_sigma(25.0) - 1.0) < 1e-12
    assert abs(bias_in_sigma(100.0) - 4.0) < 1e-9
    assert abs(bias_in_sigma(1000.0) - 40.0) < 1e-9
    assert abs(bias_in_sigma(1000.0, sources=10) - 126.5) < 0.5


def check_stacking_makes_a_shared_error_worse():
    """Noise averages down as 1/sqrt(N); a common model error does not average at all,
    so the defence that normally works is the one that fails here."""
    statistical = lambda n: 1.0/np.sqrt(n)
    systematic = lambda n: 1.0
    for n in (1, 10, 100):
        assert systematic(n) == 1.0
    assert statistical(100) < statistical(10) < statistical(1)
    assert abs(systematic(100)/statistical(100) - 10.0) < 1e-9


def check_the_crossover_snr():
    """rho ~ (1-M)^(-1/2) is 100 for the numerical-relativity floor."""
    floor = 1.0e-4
    crossover = floor**-0.5
    assert abs(crossover - 100.0) < 1e-9
    assert 25.0 < crossover < 1000.0


run([("derived      a 0.0995-wide posterior that narrowed the prior by 0.5 percent",
      check_a_narrow_posterior_can_be_a_narrow_prior),
     ("derived      two identical widths with opposite information content",
      check_the_width_alone_cannot_distinguish_the_two_cases),
     ("derived      bias in units of sigma grows linearly: 1 to 40",
      check_bias_in_sigma_grows_linearly_with_snr),
     ("derived      stacking helps the noise and not the shared model error",
      check_stacking_makes_a_shared_error_worse),
     ("derived      the crossover is rho = 100 for the NR floor",
      check_the_crossover_snr)])
