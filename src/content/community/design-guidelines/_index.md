---
aliases: /design-guidelines
title: "Design Guidelines"
subtitle: "Explore our Design Guidelines to understand the principles and best practices for creating consistent and user-friendly designs. Learn how to align your projects with our standards and ensure a seamless user experience."
---

<div class="container py-2">
<style>
.color-tag {
font-size: 0.8rem;
font-weight: 500;
display: inline-block;
padding: 2px 6px;
border-radius: 4px;
margin-left: 0; /* ensure no extra space */
}
#icons-content img {
width: 20px;
height: 20px;
object-fit: contain;
}
</style>
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#colours-content" aria-expanded="true" aria-controls="#colours-content" class="video-section-title" id="colours">
<a href="#colours" class="anchor-link">
<strong>Colours</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="false"></i>
</h3>
<div class="video collapse show" id="colours-content">
<p class="text-muted mb-3">Our colour system follows modern design principles with clearly defined roles for accessibility and consistency. Each colour role is paired with its appropriate text/icon colour to ensure proper contrast.</p>
<!-- Brand Colours -->
<h5 class="fw-bold mt-3">Brand Colours</h5>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #000000; color: #ffffff;">
<p class="fw-bold mb-1">primary</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#000000</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #ffffff; color: #000000; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onPrimary</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#ffffff</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">Used for headings, key text and call-to-action buttons</p>
</div>
</div>
</div>
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #565e64; color: #ffffff;">
<p class="fw-bold mb-1">primaryContainer</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#565e64</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #ffffff; color: #000000; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onPrimaryContainer</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#ffffff</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">Used for active states or hover styles related to the primary colour</p>
</div>
</div>
</div>
</div>
<!-- Surface Colours -->
<h5 class="fw-bold mt-4">Surface Colours</h5>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #ffffff; color: #000000;">
<p class="fw-bold mb-1">background</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#ffffff</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #212529; color: #ffffff; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onBackground</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#212529</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">The overall page background and text displayed directly on it</p>
</div>
</div>
</div>
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #f3f3f3; color: #000000;">
<p class="fw-bold mb-1">surface</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#f3f3f3</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #212529; color: #ffffff; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onSurface</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#212529</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">Used for cards or elevated sections like content boxes</p>
</div>
</div>
</div>
</div>
<!-- Accent Colours -->
<h5 class="fw-bold mt-4">Accent Colours</h5>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #50742f; color: #ffffff;">
<p class="fw-bold mb-1">tertiary</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#50742f</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #ffffff; color: #50742f; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onTertiary</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#ffffff</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">Used for highlights, icons, or accent elements that need special emphasis</p>
</div>
</div>
</div>
</div>
<!-- Feedback States -->
<h5 class="fw-bold mt-4">Feedback States</h5>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #faf0f3; color: #d12953;">
<p class="fw-bold mb-1">error</p>
<span class="color-tag" style="background-color: rgba(209,41,83,0.1)">#faf0f3</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #d12953; color: #ffffff; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onError</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#d12953</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">Used for error messages, validation feedback and critical alerts</p>
</div>
</div>
</div>
<div class="col-md-6 col-12">
<div style="border: 1px solid #e9ecef; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #d4f2d4; color: #000000;">
<p class="fw-bold mb-1">success</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#d4f2d4</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #5ad65a; color: #000000; border-left: 1px solid #e9ecef;">
<p class="fw-bold mb-1">onSuccess</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#5ad65a</span>
</div>
</div>
<div style="background-color: #f8f9fa; border-top: 1px solid #e9ecef; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #6c757d;">Used for success messages, confirmations and positive feedback</p>
</div>
</div>
</div>
</div>
<!-- Usage Guidelines -->
<div class="mt-4">
<p class="fw-bold mb-1">Usage Guidelines</p>
<ul class="mb-0" style="font-size: 0.8rem;">
<li><strong>Always use colour pairs:</strong> When using a background colour, always use its corresponding "on" colour for text and icons to ensure proper contrast.</li>
<li><strong>Primary colours:</strong> Reserve for the most important elements like main navigation, call-to-action buttons and key headings.</li>
<li><strong>Tertiary accent:</strong> Use sparingly for highlights, badges, or elements that need to stand out without competing with primary actions.</li>
<li><strong>Surface colours:</strong> Use for cards, panels and content areas to create visual hierarchy and depth.</li>
</ul>
</div>
<!-- Dark Mode Colour Palette -->
<div class="p-4 mt-4" style="background-color: #212529; color: #ffffff;">
<h5 class="fw-bold mb-1">Dark Mode Colour Palette</h5>
<p style="color: #ffffff; font-size: 0.8rem;">The dark mode variant of our colour system, designed for low-light environments and user preference.</p>
<h6 class="fw-bold mt-3">Brand Colours</h6>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #ffffff; color: #000000;">
<p class="fw-bold mb-1">primary</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#ffffff</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #000000; color: #ffffff; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onPrimary</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#000000</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">Used for headings, key text and call-to-action buttons</p>
</div>
</div>
</div>
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #404448; color: #e8e8e8;">
<p class="fw-bold mb-1">primaryContainer</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#404448</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #e8e8e8; color: #000000; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onPrimaryContainer</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#e8e8e8</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">Used for active states or hover styles related to the primary colour</p>
</div>
</div>
</div>
</div>
<h6 class="fw-bold mt-3">Surface Colours</h6>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #212529; color: #f0f0f0;">
<p class="fw-bold mb-1">background</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#212529</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #f0f0f0; color: #212529; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onBackground</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#F0F0F0</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">The overall page background and text displayed directly on it</p>
</div>
</div>
</div>
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #131618; color: #f2f2f2;">
<p class="fw-bold mb-1">surface</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#131618</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #f2f2f2; color: #000000; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onSurface</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#F2F2F2</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">Used for cards or elevated sections like content boxes</p>
</div>
</div>
</div>
</div>
<h6 class="fw-bold mt-3">Accent Colours</h6>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #9FCF7F; color: #1a2e1a;">
<p class="fw-bold mb-1">tertiary</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#9FCF7F</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #1a2e1a; color: #9FCF7F; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onTertiary</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#1a2e1a</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">Used for highlights, icons, or accent elements that need special emphasis</p>
</div>
</div>
</div>
</div>
<h6 class="fw-bold mt-3">Feedback States</h6>
<div class="row g-3 mb-4">
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #3d1a1a; color: #ffb3ba;">
<p class="fw-bold mb-1">error</p>
<span class="color-tag" style="color: #ffffff; background-color: rgba(255,255,255,0.2)">#3d1a1a</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #ffb3ba; color: #3d1a1a; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onError</p>
<span class="color-tag" style="background-color: rgba(0,0,0,0.1)">#ffb3ba</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">Used for error messages, validation feedback and critical alerts</p>
</div>
</div>
</div>
<div class="col-md-6 col-12">
<div style="border: 1px solid #343a40; border-radius: 4px; overflow: hidden;">
<div class="d-flex">
<div class="flex-fill text-center py-3" style="background-color: #3d8a3d; color: #000000;">
<p class="fw-bold mb-1">success</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#3d8a3d</span>
</div>
<div class="flex-fill text-center py-3" style="background-color: #b8ffb8; color: #000000; border-left: 1px solid #343a40;">
<p class="fw-bold mb-1">onSuccess</p>
<span class="color-tag" style="color: #000000; background-color: rgba(0,0,0,0.08)">#b8ffb8</span>
</div>
</div>
<div style="background-color: #2a2e32; border-top: 1px solid #343a40; padding: 8px 16px;">
<p class="mb-0" style="font-size: 0.8rem; color: #adb5bd;">Used for success messages, confirmations and positive feedback</p>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#terminology-content" aria-expanded="false" aria-controls="" class="video-section-title" id="terminology">
<a href="#terminology" class="anchor-link fw-semibold">
<strong>Terminology</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="terminology-content">
<p style="margin-top: 0px;">
“<strong>Open Data Hub</strong>” is the official and only correct name of the platform. <br>
Acronyms and alternative spellings should be avoided, including (but not limited to) examples such as ODH, OpenDataHub (without spaces), OpenData Hub (with incorrect spacing), or open data hub (uncapitalised).<br>
Please also note that <strong>OPENDATAHUB™</strong> is a registered trademark in Europe.
</p>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#typography-content" aria-expanded="false" aria-controls="" class="video-section-title" id="typography">
<a href="#typography" class="anchor-link fw-semibold">
<strong>Typography</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="typography-content">
<p style="margin-top: 0px;"> The font used is Source Sans Pro font, the body text is 16px </p>
<div>
<p class="fw-bold ">CHARACTERS</p>
</div>
<div class="row gy-4">
<div class="col-lg-8">
<p style="white-space: normal; word-break: break-word; overflow-wrap: break-word;">
A​‌B​‌C​‌Ć​‌Č​‌D​‌Đ​‌E​‌F​‌G​‌H​‌I​‌J​‌K​‌L​‌M​‌N​‌O​‌P​‌Q​‌R​‌S​‌Š​‌T​‌U​‌V​‌W​‌X​‌Y​‌Z​‌Ž​‌a​‌b​‌c​‌č​‌ć​‌d​‌đ​‌e​‌f​‌g​‌h​‌i​‌j​‌k​‌l​‌m​‌n​‌o​‌p​‌q​‌r​‌s​‌š​‌t​‌u​‌v​‌w​‌x​‌y​‌z​‌ž​‌А​‌Б​‌В​‌Г​‌Ґ​‌Д​‌Ђ​‌Е​‌Ё​‌Є​‌Ж​‌З​‌Ѕ​‌И​‌І​‌Ї​‌Й​‌Ј​‌К​‌Л​‌Љ​‌М​‌Н​‌Њ​‌О​‌П​‌Р​‌С​‌Т​‌Ћ​‌У​‌Ў​‌Ф​‌Х​‌Ц​‌Ч​‌Џ​‌Ш​‌Щ​‌Ъ​‌Ы​‌Ь​‌Э​‌Ю​‌Я​‌а​‌б​‌в​‌г​‌ґ​‌д​‌ђ​‌е​‌ё​‌є​‌ж​‌з​‌ѕ​‌и​‌і​‌ї​‌й​‌ј​‌к​‌л​‌љ​‌м​‌н​‌њ​‌о​‌п​‌р​‌с​‌т​‌ћ​‌у​‌ў​‌ф​‌х​‌ц​‌ч​‌џ​‌ш​‌щ​‌ъ​‌ы​‌ь​‌э​‌ю​‌я​‌Α​‌Β​‌Γ​‌Δ​‌Ε​‌Ζ​‌Η​‌Θ​‌Ι​‌Κ​‌Λ​‌Μ​‌Ν​‌Ξ​‌Ο​‌Π​‌Ρ​‌Σ​‌Τ​‌Υ​‌Φ​‌Χ​‌Ψ​‌Ω​‌α​‌β​‌γ​‌δ​‌ε​‌ζ​‌η​‌θ​‌ι​‌κ​‌λ​‌μ​‌ν​‌ξ​‌ο​‌π​‌ρ​‌σ​‌τ​‌υ​‌φ​‌χ​‌ψ​‌ω​‌ά​‌Ά​‌έ​‌Έ​‌έ​‌Ή​‌ί​‌ϊ​‌ΐ​‌Ί​‌ό​‌Ό​‌ύ​‌ΰ​‌ϋ​‌Ύ​‌Ϋ​‌ὰ​‌ά​‌ὲ​‌έ​‌ὴ​‌ή​‌ὶ​‌ί​‌ὸ​‌ό​‌ὺ​‌ύ​‌ὼ​‌ώ​‌Ώ​‌Ă​‌Â​‌Ê​‌Ô​‌Ơ​‌Ư​‌ă​‌â​‌ê​‌ô​‌ơ​‌ư​‌1​‌2​‌3​‌4​‌5​‌6​‌7​‌8​‌9​‌0​‌‘​‌?​‌’​‌“​‌!​‌”​‌(​‌%​‌)​‌[​‌#​‌]​‌{​‌@​‌}​‌/​‌&​‌\​‌<​‌-​‌+​‌÷​‌×​‌=​‌>​‌®​‌©​‌$​‌€​‌£​‌¥​‌¢​‌:​‌;​‌,​‌.​‌*
</p>
</div>
<!-- Styles Section -->
<p class="fw-bold">STYLES</p>
<div class="row row-cols-lg-2">
<!-- Regular -->
<div class="col">
<p>Regular</p>
<p style="white-space: normal; word-break: break-word; overflow-wrap: break-word;">
A​‌B​‌C​‌Ć​‌Č​‌D​‌Đ​‌E​‌F​‌G​‌H​‌I​‌J​‌K​‌L​‌M​‌N​‌O​‌P​‌Q​‌R​‌S​‌Š​‌T​‌U​‌V​‌W​‌X​‌Y​‌Z​‌Ž​‌a​‌b​‌c​‌č​‌ć​‌d​‌đ​‌e​‌f​‌g​‌h​‌i​‌j​‌k​‌l​‌m​‌n​‌o​‌p​‌q​‌r​‌s​‌š​‌t​‌u​‌v​‌w​‌x​‌y​‌z​‌ž​‌А​‌Б​‌В​‌Г​‌Ґ​‌Д​‌Ђ​‌Е​‌Ё​‌Є​‌Ж​‌З​‌Ѕ​‌И​‌І​‌Ї​‌Й​‌Ј​‌К​‌Л​‌Љ​‌М​‌Н​‌Њ​‌О​‌П​‌Р​‌С​‌Т​‌Ћ​‌У​‌Ў​‌Ф​‌Х​‌Ц​‌Ч​‌Џ​‌Ш​‌Щ​‌Ъ​‌Ы​‌Ь​‌Э​‌Ю​‌Я​‌а​‌б​‌в​‌г​‌ґ​‌д​‌ђ​‌е​‌ё​‌є​‌ж​‌з​‌ѕ​‌и​‌і​‌ї​‌й​‌ј​‌к​‌л​‌љ​‌м​‌н​‌њ​‌о​‌п​‌р​‌с​‌т​‌ћ​‌у​‌ў​‌ф​‌х​‌ц​‌ч​‌џ​‌ш​‌щ​‌ъ​‌ы​‌ь​‌э​‌ю​‌я​‌Α​‌Β​‌Γ​‌Δ​‌Ε​‌Ζ​‌Η​‌Θ​‌Ι​‌Κ​‌Λ​‌Μ​‌Ν​‌Ξ​‌Ο​‌Π​‌Ρ​‌Σ​‌Τ​‌Υ​‌Φ​‌Χ​‌Ψ​‌Ω​‌α​‌β​‌γ​‌δ​‌ε​‌ζ​‌η​‌θ​‌ι​‌κ​‌λ​‌μ​‌ν​‌ξ​‌ο​‌π​‌ρ​‌σ​‌τ​‌υ​‌φ​‌χ​‌ψ​‌ω​‌ά​‌Ά​‌έ​‌Έ​‌έ​‌Ή​‌ί​‌ϊ​‌ΐ​‌Ί​‌ό​‌Ό​‌ύ​‌ΰ​‌ϋ​‌Ύ​‌Ϋ​‌ὰ​‌ά​‌ὲ​‌έ​‌ὴ​‌ή​‌ὶ​‌ί​‌ὸ​‌ό​‌ὺ​‌ύ​‌ὼ​‌ώ​‌Ώ​‌Ă​‌Â​‌Ê​‌Ô​‌Ơ​‌Ư​‌ă​‌â​‌ê​‌ô​‌ơ​‌ư​‌1​‌2​‌3​‌4​‌5​‌6​‌7​‌8​‌9​‌0​‌‘​‌?​‌’​‌“​‌!​‌”​‌(​‌%​‌)​‌[​‌#​‌]​‌{​‌@​‌}​‌/​‌&​‌\​‌<​‌-​‌+​‌÷​‌×​‌=​‌>​‌®​‌©​‌$​‌€​‌£​‌¥​‌¢​‌:​‌;​‌,​‌.​‌*
</p>
</div>
<!-- Regular Italic -->
<div class="col">
<p><i>Regular Italic</i></p>
<p style="white-space: normal; word-break: break-word; overflow-wrap: break-word;">
<i>A​‌B​‌C​‌Ć​‌Č​‌D​‌Đ​‌E​‌F​‌G​‌H​‌I​‌J​‌K​‌L​‌M​‌N​‌O​‌P​‌Q​‌R​‌S​‌Š​‌T​‌U​‌V​‌W​‌X​‌Y​‌Z​‌Ž​‌a​‌b​‌c​‌č​‌ć​‌d​‌đ​‌e​‌f​‌g​‌h​‌i​‌j​‌k​‌l​‌m​‌n​‌o​‌p​‌q​‌r​‌s​‌š​‌t​‌u​‌v​‌w​‌x​‌y​‌z​‌ž​‌А​‌Б​‌В​‌Г​‌Ґ​‌Д​‌Ђ​‌Е​‌Ё​‌Є​‌Ж​‌З​‌Ѕ​‌И​‌І​‌Ї​‌Й​‌Ј​‌К​‌Л​‌Љ​‌М​‌Н​‌Њ​‌О​‌П​‌Р​‌С​‌Т​‌Ћ​‌У​‌Ў​‌Ф​‌Х​‌Ц​‌Ч​‌Џ​‌Ш​‌Щ​‌Ъ​‌Ы​‌Ь​‌Э​‌Ю​‌Я​‌а​‌б​‌в​‌г​‌ґ​‌д​‌ђ​‌е​‌ё​‌є​‌ж​‌з​‌ѕ​‌и​‌і​‌ї​‌й​‌ј​‌к​‌л​‌љ​‌м​‌н​‌њ​‌о​‌п​‌р​‌с​‌т​‌ћ​‌у​‌ў​‌ф​‌х​‌ц​‌ч​‌џ​‌ш​‌щ​‌ъ​‌ы​‌ь​‌э​‌ю​‌я​‌Α​‌Β​‌Γ​‌Δ​‌Ε​‌Ζ​‌Η​‌Θ​‌Ι​‌Κ​‌Λ​‌Μ​‌Ν​‌Ξ​‌Ο​‌Π​‌Ρ​‌Σ​‌Τ​‌Υ​‌Φ​‌Χ​‌Ψ​‌Ω​‌α​‌β​‌γ​‌δ​‌ε​‌ζ​‌η​‌θ​‌ι​‌κ​‌λ​‌μ​‌ν​‌ξ​‌ο​‌π​‌ρ​‌σ​‌τ​‌υ​‌φ​‌χ​‌ψ​‌ω​‌ά​‌Ά​‌έ​‌Έ​‌έ​‌Ή​‌ί​‌ϊ​‌ΐ​‌Ί​‌ό​‌Ό​‌ύ​‌ΰ​‌ϋ​‌Ύ​‌Ϋ​‌ὰ​‌ά​‌ὲ​‌έ​‌ὴ​‌ή​‌ὶ​‌ί​‌ὸ​‌ό​‌ὺ​‌ύ​‌ὼ​‌ώ​‌Ώ​‌Ă​‌Â​‌Ê​‌Ô​‌Ơ​‌Ư​‌ă​‌â​‌ê​‌ô​‌ơ​‌ư​‌1​‌2​‌3​‌4​‌5​‌6​‌7​‌8​‌9​‌0​‌‘​‌?​‌’​‌“​‌!​‌”​‌(​‌%​‌)​‌[​‌#​‌]​‌{​‌@​‌}​‌/​‌&​‌\​‌<​‌-​‌+​‌÷​‌×​‌=​‌>​‌®​‌©​‌$​‌€​‌£​‌¥​‌¢​‌:​‌;​‌,​‌.​‌*​‌</i>
</p>
</div>
<!-- Bold -->
<div class="col">
<p><b>Bold</b></p>
<p style="white-space: normal; word-break: break-word; overflow-wrap: break-word;">
<b>A​‌B​‌C​‌Ć​‌Č​‌D​‌Đ​‌E​‌F​‌G​‌H​‌I​‌J​‌K​‌L​‌M​‌N​‌O​‌P​‌Q​‌R​‌S​‌Š​‌T​‌U​‌V​‌W​‌X​‌Y​‌Z​‌Ž​‌a​‌b​‌c​‌č​‌ć​‌d​‌đ​‌e​‌f​‌g​‌h​‌i​‌j​‌k​‌l​‌m​‌n​‌o​‌p​‌q​‌r​‌s​‌š​‌t​‌u​‌v​‌w​‌x​‌y​‌z​‌ž​‌А​‌Б​‌В​‌Г​‌Ґ​‌Д​‌Ђ​‌Е​‌Ё​‌Є​‌Ж​‌З​‌Ѕ​‌И​‌І​‌Ї​‌Й​‌Ј​‌К​‌Л​‌Љ​‌М​‌Н​‌Њ​‌О​‌П​‌Р​‌С​‌Т​‌Ћ​‌У​‌Ў​‌Ф​‌Х​‌Ц​‌Ч​‌Џ​‌Ш​‌Щ​‌Ъ​‌Ы​‌Ь​‌Э​‌Ю​‌Я​‌а​‌б​‌в​‌г​‌ґ​‌д​‌ђ​‌е​‌ё​‌є​‌ж​‌з​‌ѕ​‌и​‌і​‌ї​‌й​‌ј​‌к​‌л​‌љ​‌м​‌н​‌њ​‌о​‌п​‌р​‌с​‌т​‌ћ​‌у​‌ў​‌ф​‌х​‌ц​‌ч​‌џ​‌ш​‌щ​‌ъ​‌ы​‌ь​‌э​‌ю​‌я​‌Α​‌Β​‌Γ​‌Δ​‌Ε​‌Ζ​‌Η​‌Θ​‌Ι​‌Κ​‌Λ​‌Μ​‌Ν​‌Ξ​‌Ο​‌Π​‌Ρ​‌Σ​‌Τ​‌Υ​‌Φ​‌Χ​‌Ψ​‌Ω​‌α​‌β​‌γ​‌δ​‌ε​‌ζ​‌η​‌θ​‌ι​‌κ​‌λ​‌μ​‌ν​‌ξ​‌ο​‌π​‌ρ​‌σ​‌τ​‌υ​‌φ​‌χ​‌ψ​‌ω​‌ά​‌Ά​‌έ​‌Έ​‌έ​‌Ή​‌ί​‌ϊ​‌ΐ​‌Ί​‌ό​‌Ό​‌ύ​‌ΰ​‌ϋ​‌Ύ​‌Ϋ​‌ὰ​‌ά​‌ὲ​‌έ​‌ὴ​‌ή​‌ὶ​‌ί​‌ὸ​‌ό​‌ὺ​‌ύ​‌ὼ​‌ώ​‌Ώ​‌Ă​‌Â​‌Ê​‌Ô​‌Ơ​‌Ư​‌ă​‌â​‌ê​‌ô​‌ơ​‌ư​‌1​‌2​‌3​‌4​‌5​‌6​‌7​‌8​‌9​‌0​‌‘​‌?​‌’​‌“​‌!​‌”​‌(​‌%​‌)​‌[​‌#​‌]​‌{​‌@​‌}​‌/​‌&​‌\​‌<​‌-​‌+​‌÷​‌×​‌=​‌>​‌®​‌©​‌$​‌€​‌£​‌¥​‌¢​‌:​‌;​‌,​‌.​‌*​‌</b>
</p>
</div>
<!-- Bold Italic -->
<div class="col">
<p><b><i>Bold Italic</i></b></p>
<p style="white-space: normal; word-break: break-word; overflow-wrap: break-word;">
<b><i>A​‌B​‌C​‌Ć​‌Č​‌D​‌Đ​‌E​‌F​‌G​‌H​‌I​‌J​‌K​‌L​‌M​‌N​‌O​‌P​‌Q​‌R​‌S​‌Š​‌T​‌U​‌V​‌W​‌X​‌Y​‌Z​‌Ž​‌a​‌b​‌c​‌č​‌ć​‌d​‌đ​‌e​‌f​‌g​‌h​‌i​‌j​‌k​‌l​‌m​‌n​‌o​‌p​‌q​‌r​‌s​‌š​‌t​‌u​‌v​‌w​‌x​‌y​‌z​‌ž​‌А​‌Б​‌В​‌Г​‌Ґ​‌Д​‌Ђ​‌Е​‌Ё​‌Є​‌Ж​‌З​‌Ѕ​‌И​‌І​‌Ї​‌Й​‌Ј​‌К​‌Л​‌Љ​‌М​‌Н​‌Њ​‌О​‌П​‌Р​‌С​‌Т​‌Ћ​‌У​‌Ў​‌Ф​‌Х​‌Ц​‌Ч​‌Џ​‌Ш​‌Щ​‌Ъ​‌Ы​‌Ь​‌Э​‌Ю​‌Я​‌а​‌б​‌в​‌г​‌ґ​‌д​‌ђ​‌е​‌ё​‌є​‌ж​‌з​‌ѕ​‌и​‌і​‌ї​‌й​‌ј​‌к​‌л​‌љ​‌м​‌н​‌њ​‌о​‌п​‌р​‌с​‌т​‌ћ​‌у​‌ў​‌ф​‌х​‌ц​‌ч​‌џ​‌ш​‌щ​‌ъ​‌ы​‌ь​‌э​‌ю​‌я​‌Α​‌Β​‌Γ​‌Δ​‌Ε​‌Ζ​‌Η​‌Θ​‌Ι​‌Κ​‌Λ​‌Μ​‌Ν​‌Ξ​‌Ο​‌Π​‌Ρ​‌Σ​‌Τ​‌Υ​‌Φ​‌Χ​‌Ψ​‌Ω​‌α​‌β​‌γ​‌δ​‌ε​‌ζ​‌η​‌θ​‌ι​‌κ​‌λ​‌μ​‌ν​‌ξ​‌ο​‌π​‌ρ​‌σ​‌τ​‌υ​‌φ​‌χ​‌ψ​‌ω​‌ά​‌Ά​‌έ​‌Έ​‌έ​‌Ή​‌ί​‌ϊ​‌ΐ​‌Ί​‌ό​‌Ό​‌ύ​‌ΰ​‌ϋ​‌Ύ​‌Ϋ​‌ὰ​‌ά​‌ὲ​‌έ​‌ὴ​‌ή​‌ὶ​‌ί​‌ὸ​‌ό​‌ὺ​‌ύ​‌ὼ​‌ώ​‌Ώ​‌Ă​‌Â​‌Ê​‌Ô​‌Ơ​‌Ư​‌ă​‌â​‌ê​‌ô​‌ơ​‌ư​‌1​‌2​‌3​‌4​‌5​‌6​‌7​‌8​‌9​‌0​‌‘​​‌?​‌’​‌“​‌!​‌”​‌(​‌%​‌)​‌[​‌#​‌]​‌{​‌@​‌}​‌/​‌&​‌\​‌<​‌-​‌+​‌÷​‌×​‌=​‌>​‌®​‌©​‌$​‌€​‌£​‌¥​‌¢​‌:​‌;​‌,​‌.​‌*‌</i></b>
</p>
</div>
</div>
<div>
<p class="fw-bold ">HEADINGS</p>
</div>
<div class="row">
<div class="col-lg-6">
<h1>H1 Heading</h1>
<h2>H2 Heading</h2>
<h3>H3 Heading</h3>
<h4 style="font-size: 1.125rem;">H4 Heading</h4>
<h5 style="font-size: 1rem;">H5 Heading</h5>
</div>
<div class="col-lg-6">
<!-- Title -->
<h1>This is a Title</h1>
<!-- Section Title -->
<h2 class="fw-bold">This is a Section Title</h2>
</div>
</div>
<div>
<p class="fw-bold ">TEXTS</p>
</div>
<div class="col-lg" style="margin-top: 0px;">
<!-- Link -->
<div class="mb-4">
<p
class="fw-semibold"
style="width:fit-content; cursor: pointer; text-decoration: none;"
onmouseover="this.style.textDecoration='underline';"
onmouseout="this.style.textDecoration='none';">
This is a Link
</p>
</div>
<!-- Quote -->
<div class="testimonial-quote group" style="padding: 0; margin: 0;">
<div class="quote-container" style="padding: 0; margin: 0;">
<blockquote style="padding: 0; margin: 0;">
<p>This is a Quote</p>
</blockquote>
<cite style="padding: 0; margin: 0;">
<span>Author</span><br>
This is the affiliation<br>
</cite>
</div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#button-content" aria-expanded="false" aria-controls="" class="video-section-title" id="button">
<a href="#button" class="anchor-link fw-semibold">
<strong>Buttons</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="button-content">
<div class="row">
<div class="col-lg-8">
<button class="btn btn-primary">Primary button</button>
<button class="btn btn-secondary">Secondary button</button>
</div>
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;"  data-bs-toggle="collapse" data-bs-target="#forms-content" aria-expanded="false" aria-controls="" class="video-section-title" id="forms">
<a href="#forms" class="anchor-link fw-semibold">
<strong>Forms</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="forms-content">
<div class="btn btn-primary py-3 px-4 no-after d-inline-flex gap-4 align-items-center">
<h2><i class="fa fa-envelope" aria-hidden="true"></i></h2>
<div class="text-start">
<h5 class="d-flex align-items-center gap-2 bold">Send us an E-mail</h5>
<span>example@mail.com</span>
</div>
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#logos-content" aria-expanded="false" aria-controls="" class="video-section-title" id="logos">
<a href="#logos" class="anchor-link fw-semibold">
<strong>Logos</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="logos-content">
<div class="row gy-4">
<div class="col-lg-2 col-md-6 col-12 flex-column">
<div class="border border-black">
<img src="https://cloud.opendatahub.com/index.php/apps/files_sharing/publicpreview/dimRZHxYYw8rc6b?file=/Logo_RBG/Black/OpenDataHub_Logo_BK-RGB.jpg&fileId=428554&x=960&y=600&a=true" alt=""/>
</div>
<a href="https://cloud.opendatahub.com/index.php/s/wzrFnZRHF23TkMj">
<p
style="cursor: pointer;"
onmouseover="this.style.textDecoration='underline';"
onmouseout="this.style.textDecoration='none';">
Black</p>
</a>
</div>
<div class="col-lg-2 col-md-6 col-12 d-flex flex-column">
<img
src="https://cloud.opendatahub.com/index.php/apps/files_sharing/publicpreview/dimRZHxYYw8rc6b?file=/Logo_RBG/White/OpenDataHub_Logo_WH-RGB.jpg&fileId=428560&x=1920&y=1200&a=true">
<a href="https://cloud.opendatahub.com/index.php/s/9oPdoTfyiR8NFnC">
<p
style="cursor: pointer;"
onmouseover="this.style.textDecoration='underline';"
onmouseout="this.style.textDecoration='none';">
White</p>
</a>
</div>
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#icons-content" aria-expanded="false" aria-controls="" class="video-section-title" id="icons">
<a href="#icons" class="anchor-link fw-semibold">
<strong>Icons</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="icons-content">
<div class="d-flex mb-3 gap-3">
<img src="/icon/Calendar.svg" data-bs-toggle="tooltip" title="Calendar" alt title/>
<img src="/icon/ChangeImage.svg" data-bs-toggle="tooltip" title="Change Image" alt title/>
<img src="/icon/close.svg" data-bs-toggle="tooltip" title="Close" alt title/>
<img src="/icon/download_copy.svg" data-bs-toggle="tooltip" title="Download Copy" alt title/>
<img src="/icon/drag&drop.svg" data-bs-toggle="tooltip" title="Drag & Drop" alt title/>
<img src="/icon/duplicate.svg" data-bs-toggle="tooltip" title="Duplicate" alt title/>
<img src="/icon/expanded.svg" data-bs-toggle="tooltip" title="Expanded" alt title/>
<img src="/icon/Fullscreen.svg" data-bs-toggle="tooltip" title="Fullscreen" alt title/>
<img src="/icon/language.svg" data-bs-toggle="tooltip" title="Language" alt title/>
<img src="/icon/Loading.svg" data-bs-toggle="tooltip" title="Loading" alt title/>
<img src="/icon/not_selected.svg" data-bs-toggle="tooltip" title="Not Selected" alt title/>
<img src="/icon/push.svg" data-bs-toggle="tooltip" title="Push" alt title/>
<img src="/icon/Schließen.svg" data-bs-toggle="tooltip" title="Close (DE)" alt title/>
<img src="/icon/selected.svg" data-bs-toggle="tooltip" title="Selected" alt title/>
<img src="/icon/Stop.svg" data-bs-toggle="tooltip" title="Stop" alt title/>
<img src="/icon/Tooltip.svg" data-bs-toggle="tooltip" title="Tooltip" alt title/>
<img src="/icon/Tooltip2.svg" data-bs-toggle="tooltip" title="Tooltip 2" alt title/>
<img src="/icon/upload_copy.svg" data-bs-toggle="tooltip" title="Upload Copy" alt title/>
<img src="/icon/yes.svg" data-bs-toggle="tooltip" title="Yes" alt title/>
<img src="/icon/edit.svg" data-bs-toggle="tooltip" title="Edit" alt title/>
</div>
<div class="d-flex mb-3 gap-3">
<img src="/icon/Accomodation.svg" data-bs-toggle="tooltip" title="Accommodation" alt title/>
<img src="/icon/AccomodationFutures.svg" data-bs-toggle="tooltip" title="Accommodation Features" alt title/>
<img src="/icon/Accomodationtype.svg" data-bs-toggle="tooltip" title="Accommodation Type" alt title/>
<img src="/icon/Activity.svg" data-bs-toggle="tooltip" title="Activity" alt title/>
<img src="/icon/Agency.svg" data-bs-toggle="tooltip" title="Agency" alt title/>
<img src="/icon/Article.svg" data-bs-toggle="tooltip" title="Article" alt title/>
<img src="/icon/Automated.svg" data-bs-toggle="tooltip" title="Automated" alt title/>
<img src="/icon/clock.svg" data-bs-toggle="tooltip" title="Clock" alt title/>
<img src="/icon/Dataanalyst.svg" data-bs-toggle="tooltip" title="Data Analyst" alt title/>
<img src="/icon/Database.svg" data-bs-toggle="tooltip" title="Database" alt title/>
<img src="/icon/Developer.svg" data-bs-toggle="tooltip" title="Developer" alt title/>
<img src="/icon/Event.svg" data-bs-toggle="tooltip" title="Event" alt title/>
<img src="/icon/Large.svg" data-bs-toggle="tooltip" title="Large" alt title/>
<img src="/icon/Location.svg" data-bs-toggle="tooltip" title="Location" alt title/>
<img src="/icon/Number_of_records.svg" data-bs-toggle="tooltip" title="Number of Records" alt title/>
<img src="/icon/Pois.svg" data-bs-toggle="tooltip" title="POIs" alt title/>
<img src="/icon/Tags.svg" data-bs-toggle="tooltip" title="Tags" alt title/>
<img src="/icon/Terms_of_use.svg" data-bs-toggle="tooltip" title="Terms of Use" alt title/>
<img src="/icon/Turist.svg" data-bs-toggle="tooltip" title="Tourist" alt title/>
<img src="/icon/weather.svg" data-bs-toggle="tooltip" title="Weather" alt title/>
<img src="/icon/wine.svg" data-bs-toggle="tooltip" title="Wine" alt title/>
<img src="/icon/Webcam.svg" data-bs-toggle="tooltip" title="Webcam" alt title/>
</div>
<div class="d-flex mb-3 gap-3">
<img src="/icon/odh-actions.svg" data-bs-toggle="tooltip" title="Odh Actions" alt title/>
<img src="/icon/odh-arrow-trend-up.svg" data-bs-toggle="tooltip" title="Odh Arrow Trend Up" alt title/>
<img src="/icon/odh-attributes.svg" data-bs-toggle="tooltip" title="Odh Attributes" alt title/>
<img src="/icon/odh-chevron-up.svg" data-bs-toggle="tooltip" title="Odh Chevron Up" alt title/>
<img src="/icon/odh-columns.svg" data-bs-toggle="tooltip" title="Odh Columns" alt title/>
<img src="/icon/odh-diff.svg" data-bs-toggle="tooltip" title="Odh Diff" alt title/>
<img src="/icon/odh-export.svg" data-bs-toggle="tooltip" title="Odh Export" alt title/>
<img src="/icon/odh-eye.svg" data-bs-toggle="tooltip" title="Odh Eye" alt title/>
<img src="/icon/odh-filter.svg" data-bs-toggle="tooltip" title="Odh Filter" alt title/>
<img src="/icon/odh-folder.svg" data-bs-toggle="tooltip" title="Odh Folder" alt title/>
<img src="/icon/odh-integer.svg" data-bs-toggle="tooltip" title="Odh Integer" alt title/>
<img src="/icon/odh-json-diff-full.svg" data-bs-toggle="tooltip" title="Odh Json Diff Full" alt title/>
<img src="/icon/odh-json-diff-horizontal.svg" data-bs-toggle="tooltip" title="Odh Json Diff Horizontal" alt title/>
<img src="/icon/odh-json-diff-vertical.svg" data-bs-toggle="tooltip" title="Odh Json Diff Vertical" alt title/>
<img src="/icon/odh-json-diff.svg" data-bs-toggle="tooltip" title="Odh Json Diff" alt title/>
<img src="/icon/odh-language.svg" data-bs-toggle="tooltip" title="Odh Language" alt title/>
<img src="/icon/odh-link.svg" data-bs-toggle="tooltip" title="Odh Link" alt title/>
<img src="/icon/odh-plus.svg" data-bs-toggle="tooltip" title="Odh Plus" alt title/>
<img src="/icon/odh-string.svg" data-bs-toggle="tooltip" title="Odh String" alt title/>
<img src="/icon/odh-view.svg" data-bs-toggle="tooltip" title="Odh View" alt title/>
</div>
<div class="d-flex mb-3 gap-3">
<img src="/icon/Adress.svg" data-bs-toggle="tooltip" title="Address" alt title/>
<img src="/icon/Company_Name.svg" data-bs-toggle="tooltip" title="Company Name" alt title/>
<img src="/icon/Contact.svg" data-bs-toggle="tooltip" title="Contact" alt title/>
<img src="/icon/edit-big.svg" data-bs-toggle="tooltip" title="Edit (Big)" alt title/>
<img src="/icon/source.svg" data-bs-toggle="tooltip" title="Source" alt title/>
<img src="/icon/Time_period.svg" data-bs-toggle="tooltip" title="Time Period" alt title/>
<img src="/icon/POI.svg" data-bs-toggle="tooltip" title="POI" alt title/>
<img src="/icon/Events.svg" data-bs-toggle="tooltip" title="Events" alt title/>
<img src="/icon/Star.svg" data-bs-toggle="tooltip" title="Star" alt title/>
<img src="/icon/Availibility_of_data.svg" data-bs-toggle="tooltip" title="Availability of Data" alt title/>
</div>
<div class="d-flex gap-3">
<img src="/icon/external.svg" data-bs-toggle="tooltip" title="External" alt title/>
<img src="/icon/Mail.svg" data-bs-toggle="tooltip" title="Mail" alt title/>
<img src="/icon/table.svg" data-bs-toggle="tooltip" title="Table" alt title/>
</div>
</div>
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#header-content" aria-expanded="false" aria-controls="" class="video-section-title" id="header">
<a href="#header" class="anchor-link fw-semibold">
<strong>Header</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="header-content">
<p style="margin-top: 0px;"> From left to right, the header must include:
</p>
<ul><li><b>Page title</b>, placed inside a rectangle with fixed dimensions.</li>
The font must follow these specifications:
<ul><li>Source Sans Pro Bold, uppercase</li>
<li>Body 17px with line height 20px</li>
<li>Secondary colour #000000</li>
</ul>
</ul>
<ul><li><b>Navigation bar</b> with main links, which may include dropdown menus indicated by small downward arrows to display sub-items.</li>
The font must follow these specifications:
<ul><li>Source Sans Pro Regular, lowercase</li>
<li>Body 17px</li>
<li>Font colour #212529</li>
</ul>
</ul>
<ul><li><b>Login</b> (optional), represented by an icon.</li>
If included, a black vertical line must be added to visually separate the login from the last section.
</ul>
<ul><li><b>Open Data Hub logo</b>, which links the platform to its parent organisation.</li></ul>
<div class="row" style="width: 50%;">
<img src="/img/community/design_guidelines/DesignGuidelines_Header_scheme.jpg" alt="Header scheme" />
</div>
</div>
</div>
<div class="container py-3">
<h3 type="button" style="margin-bottom: 16px;" data-bs-toggle="collapse" data-bs-target="#footer-content" aria-expanded="false" aria-controls="" class="video-section-title" id="footer">
<a href="#footer" class="anchor-link fw-semibold">
<strong>Footer</strong>
</a>
<i class="fa fa-caret-up ms-1" aria-hidden="true"></i>
</h3>
<div class="video collapse" id="footer-content">
<p style="margin-top: 0px;"> From the top, the footer must include:
</p>
<ul><li><b>Logos</b>, linking the platform to its parent organisation.</li>
On the left, the Open Data Hub logo with the tagline "Place where data and tech are shared", placed inside a rectangle and aligned to the left.
<br>On the right, the NOI Techpark logo with the tagline "Innovation hub in Südtirol/Alto Adige", also inside a rectangle and aligned to the left.
<br>The font must follow these specifications:
<ul><li>Source Sans Pro Bold, lowercase</li>
<li>Body 20px, line height 35px</li>
<li>Secondary colour #000000</li>
</ul>
</ul>
<ul><li><b>Horizontal black line</b>, separates the logos from the following sections.</li></ul>
<ul><li><b>Four sections</b> arranged in columns: <b>Services</b>, <b>Quickstart</b>, <b>Community</b> and <b>Social Media</b>.</li>
Each section contains useful links, which are underlined on hover to improve usability.
<br>The font must follow these specifications:
<ul><li>Source Sans Pro Regular & Bold (only for section titles), lowercase </li>
<li>Body 20px, line height 35px</li>
<li>Font colour #212529</li>
</ul>
</ul>
<div class="row" style="width: 50%;">
<img src="/img/community/design_guidelines/DesignGuidelines_Footer_scheme.jpg" alt="Footer scheme" />
</div>
</div>
</div>
