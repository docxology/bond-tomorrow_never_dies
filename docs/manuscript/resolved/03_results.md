# Results

## Disinformation propagation

Social spread alone converts 3.3% of the network. Adding
Carver's broadcast multiplies that by 19.3x, ending at a
64.2% belief share with an echo-chamber coefficient of
0.935 and an amplification of 2.14 believers per
directly-exposed agent — the broadcast does not merely seed the belief, it
recruits the social channel that then carries it. @fig:disinformation shows
both trajectories.

![Believing fraction over time: media campaign vs no-media baseline](../../../output/figures/disinformation_propagation.png){#fig:disinformation}

## Narrative control

Bounded-confidence dynamics reveal *for whom* the message lands. Under a reach
of the media campaign, the audience mean is pulled 54.2%
toward the manufactured line (0.85), reaching a consensus of
0.691, while the opinion variance stays at
0.0202 and the bimodal split of 0.402 shows
the audience fragmenting into detached opinion clusters — echo chambers. The
tipping-point analysis finds that a broadcast reach of just
17.5% is enough to drive the discrete belief model past a
majority. @fig:narrative shows the opinion trajectory under the campaign.

![Narrative control: bounded-confidence opinion dynamics under a media campaign](../../../output/figures/narrative_control.png){#fig:narrative}

## Stealth-vessel detection

A 20.0 dB RCS reduction (from a reference target to a
stealth hull) cuts the detection range from 128.6 km to
40.7 km — a range ratio of 0.316, a
68% loss, and exactly the fourth-root radar law.
Reporting the same hull as a Rayleigh (Swerling-1) fluctuating target — the
realistic case for a ship in a sea-clutter background — leaves it detectable
only out to 25.7 km: a fading target must beat the detection
threshold across the whole integration dwell rather than at a single peak.
@fig:stealth shows the detection probability curves.

![Detection probability vs range: reference target and stealth hull](../../../output/figures/stealth_detection.png){#fig:stealth}

## Pulse compression

The radar claws the range back. An LFM waveform with 10.0 MHz
of bandwidth yields 27.0 dB of processing gain and
15.0 m of range resolution at a -13.5 dB sidelobe floor.
Treating that gain as coherent integration — with the noise bandwidth matched
to the waveform — restores the stealth hull's detection range from
40.7 km under the radar's unmodulated surveillance pulse to
108.2 km. Measured against the like-for-like baseline, an
unmodulated pulse of the *same range resolution*
(0.10 µs, reaching 22.9 km),
that is a 373% improvement — exactly the fourth root
of the gain. The two baselines are different pulses and the comparison is
stated against each explicitly: matched filtering makes range depend on pulse
energy alone, so compression does not buy range over an equally long pulse;
what it buys is that resolution stops costing range.
@fig:waveform shows the compressed-pulse envelopes of the LFM chirp and the
Barker-13 code. The Barker code buys far less gain (13x
against the chirp's 27.0 dB) but pays for it with a much cleaner
range response: a measured -22.2 dB sidelobe floor against
the chirp's -13.5 dB. The reach-vs-sidelobes tension has to be
stated carefully, because the two range claims are not comparable the way they
first appear: at equal peak power and equal pulse duration the Barker code
reaches the *same* 108.2 km as the chirp, because
matched-filter detection range depends on pulse energy alone and the code's
lower gain (13x) is offset by its proportionally narrower
effective bandwidth. What the Barker code actually gives up is resolution — its
effective bandwidth resolves range only to 577 m against
the chirp's 15.0 m — and what it buys in return is that cleaner
-22.2 dB sidelobe floor: a lower chance that a bright
return's sidelobe masks a dim return beside it. The trade is therefore
resolution and clutter-masking performance, not reach.

![Pulse compression: matched-filter range response for LFM and Barker-13](../../../output/figures/waveform_pulse_compression.png){#fig:waveform}

## GPS-denial impact

The Walker geometry puts 8 of the 24
satellites above the 10° mask at the receiver — the
realistic count for a single epoch, not the whole constellation. With the
resulting position dilution of precision of 1.70, a clean-sky receiver
sits at 8.7 m of 1-sigma error. A 34.5 dB
jammer-to-noise ratio pulls the effective C/N0 to
10.5 dB-Hz — below the 25 dB-Hz
carrier-lock threshold, so the modelled outcome is that the receiver stops
tracking rather than reports a worse fix. The UERE formula, which has no
notion of losing lock, extrapolates 25.3 m there; that
number is reported as the extrapolation it is and not as an achieved
accuracy. Either way the jamming cascades:
0.429 of the maritime systems fail over 3
cascade rounds. @fig:gps plots position error against jammer standoff
distance.

![Position error vs jammer standoff distance (GPS denial)](../../../output/figures/gps_denial.png){#fig:gps}

## GNSS integrity (RAIM)

RAIM sets the receiver's guardrails: with 4 degrees of freedom and a
test-statistic threshold of 28.5, the horizontal and vertical
protection levels are 19.9 m and 35.8 m — comfortably inside the
maritime alert limit, so integrity is declared *available*.

Detection of a 20 m corrupted measurement is *not* a single
number, because the parity projection sees only the fraction ``P_ii`` of a
fault on satellite ``i``: that fraction runs from
0.43 to 0.60 across this geometry. The
same bias is therefore caught with 25.2% probability on the
worst-placed satellite and 54.2% on the best-placed one; the
worst case is the figure reported, because it is the one integrity has to
survive. This is the honest cost of a modest 4-degree-of-freedom
geometry: the protection level, not the detection probability, is what RAIM
guarantees at this bias size. @fig:raim shows both ramps against measurement
bias.

![RAIM: detecting a corrupted navigation measurement](../../../output/figures/raim_detection.png){#fig:raim}
