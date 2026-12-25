# Results

## Disinformation propagation

Social spread alone converts {{MEDIA_BASELINE_SHARE_PCT}}% of the network. Adding
Carver's broadcast multiplies that by {{MEDIA_CAMPAIGN_LIFT}}x, ending at a
{{MEDIA_BELIEF_SHARE_PCT}}% belief share with an echo-chamber coefficient of
{{MEDIA_ECHO_CHAMBER}} and an amplification of {{MEDIA_AMPLIFICATION}} believers per
directly-exposed agent — the broadcast does not merely seed the belief, it
recruits the social channel that then carries it. @fig:disinformation shows
both trajectories.

![Believing fraction over time: media campaign vs no-media baseline](../../output/figures/disinformation_propagation.png){#fig:disinformation}

## Narrative control

Bounded-confidence dynamics reveal *for whom* the message lands. Under a reach
of the media campaign, the audience mean is pulled {{NARRATIVE_MEDIA_CAPTURE}}%
toward the manufactured line ({{NARRATIVE_MEDIA_OPINION}}), reaching a consensus of
{{NARRATIVE_CONSENSUS}}, while the opinion variance stays at
{{NARRATIVE_POLARIZATION}} and the bimodal split of {{NARRATIVE_BIMODAL_SPLIT}} shows
the audience fragmenting into detached opinion clusters — echo chambers. The
tipping-point analysis finds that a broadcast reach of just
{{NARRATIVE_CRITICAL_REACH_PCT}}% is enough to drive the discrete belief model past a
majority. @fig:narrative shows the opinion trajectory under the campaign.

![Narrative control: bounded-confidence opinion dynamics under a media campaign](../../output/figures/narrative_control.png){#fig:narrative}

## Stealth-vessel detection

A {{STEALTH_RCS_REDUCTION_DB}} dB RCS reduction (from a reference target to a
stealth hull) cuts the detection range from {{STEALTH_REF_RANGE_KM}} km to
{{STEALTH_RANGE_KM}} km — a range ratio of {{STEALTH_RANGE_RATIO}}, a
{{STEALTH_RANGE_LOSS_PCT}}% loss, and exactly the fourth-root radar law.
Reporting the same hull as a Rayleigh (Swerling-1) fluctuating target — the
realistic case for a ship in a sea-clutter background — leaves it detectable
only out to {{STEALTH_SWERLING1_KM}} km: a fading target must beat the detection
threshold across the whole integration dwell rather than at a single peak.
@fig:stealth shows the detection probability curves.

![Detection probability vs range: reference target and stealth hull](../../output/figures/stealth_detection.png){#fig:stealth}

## Pulse compression

The radar claws the range back. An LFM waveform with {{WAVEFORM_BANDWIDTH_MHZ}} MHz
of bandwidth yields {{WAVEFORM_GAIN_DB}} dB of processing gain and
{{WAVEFORM_RES_M}} m of range resolution at a {{WAVEFORM_PSLR_DB}} dB sidelobe floor.
Treating that gain as coherent integration — with the noise bandwidth matched
to the waveform — restores the stealth hull's detection range from
{{STEALTH_RANGE_KM}} km under the radar's unmodulated surveillance pulse to
{{WAVEFORM_RANGE_KM}} km. Measured against the like-for-like baseline, an
unmodulated pulse of the *same range resolution*
({{WAVEFORM_UNMOD_WIDTH_US}} µs, reaching {{WAVEFORM_UNMOD_RANGE_KM}} km),
that is a {{WAVEFORM_IMPROVEMENT_PCT}}% improvement — exactly the fourth root
of the gain. The two baselines are different pulses and the comparison is
stated against each explicitly: matched filtering makes range depend on pulse
energy alone, so compression does not buy range over an equally long pulse;
what it buys is that resolution stops costing range.
@fig:waveform shows the compressed-pulse envelopes of the LFM chirp and the
Barker-13 code. The Barker code buys far less gain ({{WAVEFORM_BARKER_GAIN}}x
against the chirp's {{WAVEFORM_GAIN_DB}} dB) but pays for it with a much cleaner
range response: a measured {{WAVEFORM_BARKER_PSLR_DB}} dB sidelobe floor against
the chirp's {{WAVEFORM_PSLR_DB}} dB. The reach-vs-sidelobes tension has to be
stated carefully, because the two range claims are not comparable the way they
first appear: at equal peak power and equal pulse duration the Barker code
reaches the *same* {{WAVEFORM_BARKER_RANGE_KM}} km as the chirp, because
matched-filter detection range depends on pulse energy alone and the code's
lower gain ({{WAVEFORM_BARKER_GAIN}}x) is offset by its proportionally narrower
effective bandwidth. What the Barker code actually gives up is resolution — its
effective bandwidth resolves range only to {{WAVEFORM_BARKER_RES_M}} m against
the chirp's {{WAVEFORM_RES_M}} m — and what it buys in return is that cleaner
{{WAVEFORM_BARKER_PSLR_DB}} dB sidelobe floor: a lower chance that a bright
return's sidelobe masks a dim return beside it. The trade is therefore
resolution and clutter-masking performance, not reach.

![Pulse compression: matched-filter range response for LFM and Barker-13](../../output/figures/waveform_pulse_compression.png){#fig:waveform}

## GPS-denial impact

The Walker geometry puts {{GPS_VISIBLE_SATS}} of the {{GPS_SATELLITES}}
satellites above the {{GPS_MASK_ANGLE_DEG}}° mask at the receiver — the
realistic count for a single epoch, not the whole constellation. With the
resulting position dilution of precision of {{GPS_PDOP}}, a clean-sky receiver
sits at {{GPS_ERROR_CLEAN_M}} m of 1-sigma error. A {{GPS_JNR_DB}} dB
jammer-to-noise ratio pulls the effective C/N0 to
{{GPS_CNO_JAMMED_DBHZ}} dB-Hz — below the {{GPS_LOCK_THRESHOLD_DBHZ}} dB-Hz
carrier-lock threshold, so the modelled outcome is that the receiver stops
tracking rather than reports a worse fix. The UERE formula, which has no
notion of losing lock, extrapolates {{GPS_ERROR_JAMMED_M}} m there; that
number is reported as the extrapolation it is and not as an achieved
accuracy. Either way the jamming cascades:
{{GPS_CASCADE_FRACTION}} of the maritime systems fail over {{GPS_CASCADE_ROUNDS}}
cascade rounds. @fig:gps plots position error against jammer standoff
distance.

![Position error vs jammer standoff distance (GPS denial)](../../output/figures/gps_denial.png){#fig:gps}

## GNSS integrity (RAIM)

RAIM sets the receiver's guardrails: with {{RAIM_DOF}} degrees of freedom and a
test-statistic threshold of {{RAIM_THRESHOLD}}, the horizontal and vertical
protection levels are {{RAIM_HPL_M}} m and {{RAIM_VPL_M}} m — comfortably inside the
maritime alert limit, so integrity is declared *available*.

Detection of a {{RAIM_BIAS_M}} m corrupted measurement is *not* a single
number, because the parity projection sees only the fraction ``P_ii`` of a
fault on satellite ``i``: that fraction runs from
{{RAIM_PROJECTION_WORST}} to {{RAIM_PROJECTION_BEST}} across this geometry. The
same bias is therefore caught with {{RAIM_PD}}% probability on the
worst-placed satellite and {{RAIM_PD_BEST}}% on the best-placed one; the
worst case is the figure reported, because it is the one integrity has to
survive. This is the honest cost of a modest {{RAIM_DOF}}-degree-of-freedom
geometry: the protection level, not the detection probability, is what RAIM
guarantees at this bias size. @fig:raim shows both ramps against measurement
bias.

![RAIM: detecting a corrupted navigation measurement](../../output/figures/raim_detection.png){#fig:raim}
