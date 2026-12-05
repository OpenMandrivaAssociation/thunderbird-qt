# Bloatzilla's build system _sucks_
%undefine _debugsource_packages

# Set up Google API keys, see http://www.chromium.org/developers/how-tos/api-keys
# OpenMandriva key, id and secret
# For your own builds, please get your own set of keys.
%define google_api_key AIzaSyAraWnKIFrlXznuwvd3gI-gqTozL-H-8MU
%define google_default_client_id 1089316189405-m0ropn3qa4p1phesfvi2urs7qps1d79o.apps.googleusercontent.com
%define google_default_client_secret RDdr-pHq2gStY4uw0m-zxXeo
%define mozilla_api_key 9008bb7e-1e22-4038-94fe-047dd48ccc0b

%define tb_appid \{3550f703-e582-4d05-9a08-453d09bdfdc6\}
%define tb_langdir %{_datadir}/mozilla/extensions/%{tb_appid}
%define mozillalibdir %{_libdir}/%{name}-%{version}

# libxul.so is provided by libxulrunnner2.0.
%global __requires_exclude libxul.so

# The totally messed up build system insists on *.o files being ELF
# (and not LLVM bytecode)
%define _disable_lto 1

# use bundled cbindgen
# currently enabled as updating all rust deps would take eons
%global use_bundled_cbindgen  1

# This package is the Qt build. There is one objdir, installed into
# %%{mozillalibdir}. The _qt macro stays so callers of the old path
# still find the browser.
%define mozillalibdir_qt %{mozillalibdir}

%bcond_with valgrind

# The PGO profile server aborts at startup in the ABF chroot
# (user namespace clone returns EPERM, then abort, exit -11).
# znver1 was already excluded. x86_64 703038 and aarch64 703037
# die the same way. znver1 703035 published this NEVR without PGO.
%bcond_with pgo

%define build_py python

# enable use system python modules
# currently broken
%bcond_with system_python

# this seems fragile, so require the exact version or later (#58754)
%define nss_version %(pkg-config --modversion nss &>/dev/null && pkg-config --modversion nss 2>/dev/null || echo 0)
%define nspr_version %(pkg-config --modversion nspr &>/dev/null && pkg-config --modversion nspr 2>/dev/null |sed -e 's!\.0!!' || echo 0)

%define update_channel release

%define xpidir https://ftp.mozilla.org/pub/thunderbird/releases/%{version}%{?beta:%{beta}}/linux-x86_64/xpi/

# Supported l10n language lists
%define langlist ar ast be bg br ca cs da de el en_GB en_US es_AR es_ES et eu fi fr fy ga gd gl he hr hu hy id is it ja ko lt nb_NO nl nn_NO pl pt_BR pt_PT ro ru sk sl sq sr sv_SE tr uk vi zh_CN zh_TW

# Disabled l10n languages, for any reason
# - no locales-XX package:
# uu ak rm son

# Disabled hunspell dicts, for any reason (e.g. because there is no dictionary for the language)
%define disabled_dict_langlist as ast be bs bn_BD bn_IN br es_AR es_CL fi gu_IN ja kk kn ko lg mai mk ml pa_IN ta_LK si sq sr te tr zh_CN zh_TW

# Language descriptions
%define language_ak ak
%define langname_ak Akan
%define language_ar ar
%define langname_ar Arabic
%define language_ast ast
%define langname_ast Asturian
%define language_af af
%define langname_af Afrikaans
%define language_be be
%define langname_be Belarusian
%define language_bg bg
%define langname_bg Bulgarian
%define language_bn bn
%define langname_bn Bengali
%define language_br br
%define langname_br Breton
%define language_bs bs
%define langname_bs Bosnian
%define language_ca ca
%define langname_ca Catalan
%define language_cs cs
%define langname_cs Czech
%define language_cy cy
%define langname_cy Welsh
%define language_da da
%define langname_da Dansk
%define language_de de
%define langname_de German
%define language_el el
%define langname_el Greek
%define language_en_GB en-GB
%define langname_en_GB British English
%define language_en_US en-US
%define langname_en_US American English
%define language_ga ga-IE
%define langname_ga Irish
%define language_eo eo
%define langname_eo Esperanto
%define language_es_AR es-AR
%define langname_es_AR Spanish (Argentina)
%define language_es_CL es-CL
%define langname_es_CL Spanish (Chile)
%define language_es_ES es-ES
%define langname_es_ES Spanish
%define language_es_MX es-MX
%define langname_es_MX Spanish (Mexico)
%define language_et et
%define langname_et Estonian
%define language_eu eu
%define langname_eu Basque
%define language_fa fa
%define langname_fa Farsi
%define language_fi fi
%define langname_fi Finnish
%define language_fr fr
%define langname_fr French
%define language_fy fy-NL
%define langname_fy Frisian
%define language_ga_IE ga-IE
%define langname_ga_IE Irish
%define language_gd gd
%define langname_gd Scottish Gaelic
%define language_gl gl
%define langname_gl Galician
%define language_gu_IN gu-IN
%define langname_gu_IN Gujarati
%define language_he he
%define langname_he Hebrew
%define language_hi hi-IN
%define langname_hi Hindi
%define language_hr hr
%define langname_hr Croatian
%define language_hu hu
%define langname_hu Hungarian
%define language_hy hy-AM
%define langname_hy Armenian
%define language_id id
%define langname_id Indonesian
%define language_is is
%define langname_is Icelandic
%define language_it it
%define langname_it Italian
%define language_ja ja
%define langname_ja Japanese
%define language_kk kk
%define langname_kk Kazakh
%define language_ko ko
%define langname_ko Korean
%define language_km km
%define langname_km Khmer
%define language_kn kn
%define langname_kn Kannada
%define language_ku ku
%define langname_ku Kurdish
%define language_lg lg
%define langname_lg Ganda
%define language_lt lt
%define langname_lt Lithuanian
%define language_lv lv
%define langname_lv Latvian
%define language_mk mk
%define langname_mk Macedonian
%define language_mr mr
%define langname_mr Marathi
%define language_nb_NO nb-NO
%define langname_nb_NO Norwegian Bokmaal
%define language_nn_NO nn-NO
%define langname_nn_NO Norwegian Nynorsk
%define language_nl nl
%define langname_nl Dutch
%define language_nso nso
%define langname_nso Northern Sotho
%define language_pa_IN pa-IN
%define langname_pa_IN Punjabi (gurmukhi)
%define language_pl pl
%define langname_pl Polish
%define language_pt_BR pt-BR
%define langname_pt_BR Brazilian portuguese
%define language_pt_PT pt-PT
%define langname_pt_PT Portuguese
%define language_rm rm
%define langname_rm Rumantsch
%define language_ro ro
%define langname_ro Romanian
%define language_ru ru
%define langname_ru Russian
%define language_si si
%define langname_si Sinhala
%define language_sk sk
%define langname_sk Slovak
%define language_sl sl
%define langname_sl Slovenian
%define language_son son
%define langname_son So?ay
%define language_sq sq
%define langname_sq Shqipe
%define language_sr sr
%define langname_sr Serbian
%define language_sv_SE sv-SE
%define langname_sv_SE Swedish
%define language_ta ta
%define langname_ta Tamil
%define language_ta_LK ta-LK
%define langname_ta_LK Tamil (Sri Lanka)
%define language_te te
%define langname_te Telugu
%define language_th th
%define langname_th Thai
%define language_tr tr
%define langname_tr Turkish
%define language_uk uk
%define langname_uk Ukrainian
%define language_uk_UA uk-UA
%define langname_uk_UA Ukrainian
%define language_vi vi
%define langname_vi Vietnamese
%define language_zh_CN zh-CN
%define langname_zh_CN Simplified Chinese
%define language_zh_TW zh-TW
%define langname_zh_TW Traditional Chinese
%define language_zu zu
%define langname_zu Zulu

# Defaults (all languages enabled by default)
# dicts
%{expand:%(for lang in %{langlist}; do if echo " %{disabled_dict_langlist} " |grep -q " $lang "; then echo "%%define with_dict_$lang 0"; else echo "%%define with_dict_$lang 1"; fi; done)}

# Locales
%{expand:%(for lang in %{langlist}; do echo "%%global locale_$lang $(echo $lang | cut -d _ -f 1) "; done)}

%define beta b4

Summary:	Qt port of the Thunderbird email client
Name:		thunderbird-qt
# IMPORTANT: When updating, you MUST also update the l10n files by running
# download.sh after editing the version number
Version:	162.0
Release:	%{?beta:0.%{beta}.}1
License:	MPL
Group:		Networking/Mail
Url:		https://www.thunderbird.net/
Source0:	https://ftp.mozilla.org/pub/thunderbird/releases/%{version}%{?beta:%{beta}}/source/thunderbird-%{version}%{?beta:%{beta}}.source.tar.xz
%if 0%{?use_bundled_cbindgen}
Source2:	cbindgen-vendor.tar.xz
%endif
Source4:	%{name}.desktop
Source12:	mozilla-thunderbird-omv-default-prefs.js
Source13:	thunderbird-l10n-template.in
# l10n sources
%{expand:%(\
        i=500; \
        for lang in %langlist; do\
                echo "%%{expand:Source$i: %{xpidir}%%{language_$lang}.xpi}";\
                i=$[i+1];\
        done\
        )
}

Patch15:	build-arm-libopus.patch
Patch16:	firefox-103.0-glibc-2.36.patch
Patch17:	firefox-112.0.1-no-static-libstdc++.patch

Patch51:	https://src.fedoraproject.org/rpms/firefox/raw/rawhide/f/0001-GLIBCXX-fix-for-GCC-12.patch
#Patch52:	0003-Patch-glsl-optimizer-to-build-with-glibc-2.43.patch
Patch61:	https://src.fedoraproject.org/rpms/firefox/raw/rawhide/f/mozilla-1196777.patch
Patch62:	https://src.fedoraproject.org/rpms/firefox/raw/rawhide/f/mozilla-1516803.patch
# GetSystemProxyDirect is already upstream in 153+
#Patch63:	mozilla-2040125.patch

# Restore --with-system-harfbuzz (removed upstream; always vendor otherwise).
# Disabled for now: system lib + -fvisibility=hidden produces
# "undefined hidden symbol: hb_*" at libxul link time. Revisit later.
#Patch70:	firefox-system-harfbuzz.patch

# In-tree HarfBuzz: Clang 23 promotes -Wunused-template via -Wunused error pragma
Patch71:	firefox-harfbuzz-clang-unused-template.patch

# Qt support
Patch100:	0001-Bug-2054387-Build-system-add-cairo-qt-toolkit-option.patch
Patch101:	0002-Bug-2054387-widget-qt-add-exclusive-Qt-6-widget-back.patch
Patch102:	0003-Bug-2054387-IPC-wire-Chromium-message-pump-for-Qt.-r.patch
Patch103:	0004-Bug-2054387-gfx-Qt-platform-GL-EGL-and-WebRender-int.patch
Patch104:	0005-Bug-2054387-widget-gtk-share-DMABuf-helpers-with-Qt-.patch
Patch105:	0006-Bug-2054387-a11y-add-Qt-accessibility-backend.-r-acc.patch
Patch106:	0007-Bug-2054387-browser-Qt-shell-service-and-preferences.patch
Patch107:	0008-Bug-2054387-media-enable-VAAPI-DMABuf-and-WebRTC-pat.patch
Patch108:	0009-Bug-2054387-toolkit-FreeDesktop-services-and-portals.patch
Patch109:	0010-Bug-2054387-sandbox-and-misc-Qt-support-cleanups.-r-.patch
# Wire real fontconfig/Qt font options (AA, hinting, subpixel); 0004 left stubs.
Patch110:	0011-Bug-2054387-Qt-font-options-from-fontconfig.patch
# Fractional DPR: keep stable device size so pages do not 1px-shake on reflow.
Patch111:	0012-Bug-2054387-Qt-stabilize-DPR-size-round-trip.patch
# Overlay scrollbars: avoid layout shift when ads cross overflow threshold.
Patch112:	0013-Bug-2054387-Qt-force-overlay-scrollbars.patch
# Wayland HiDPI: re-read devicePixelRatio after map; notify Gecko on scale change.
Patch113:	0014-Bug-2054387-Qt-handle-devicePixelRatio-scale-changes.patch
# Content sandbox: writable user fontconfig cache (fixes "No writable cache dirs").
Patch114:	0015-Bug-2054387-sandbox-writable-user-fontconfig-cache.patch
# Wayland activation reclaim series (shared with Thunderbird toolkit patches;
# numbering matches TB 0017–0024 — skip 0016 which is TB-only mail shell).
Patch115:	0017-Bug-2054387-Qt-keep-chrome-active-with-nofocus-popups.patch
Patch116:	0018-Bug-2054387-Qt-reclaim-activation-after-nofocus-popups.patch
Patch117:	0019-Bug-2054387-Qt-reclaim-after-dialog-idle-activation.patch
Patch118:	0020-Bug-2054387-Qt-stop-activation-reclaim-input-thrash.patch
Patch119:	0021-Bug-2054387-Qt-never-reclaim-activation-from-focus-handlers.patch
Patch120:	0022-Bug-2054387-Qt-clear-WindowTransparentForInput-on-Enable.patch
Patch121:	0023-Bug-2054387-Qt-safe-stacking-reclaim-without-focus-loops.patch
# Modal/dialog present, secondary top-level SW present, theme/tooltip paint,
# geometry deadband, mouse button state (from TB in-tree validation).
Patch122:	0024-Bug-2054387-Qt-modal-compose-theme-and-geometry-stabilization.patch
# Firefox 160 replaced PrintTargetPDF with PrintTargetSkPDF.
Patch123:	0025-Bug-2054387-Qt-drop-removed-PrintTargetPDF-sources.patch
# widget/gtk/vaapitest was removed in Firefox 160.
Patch124:	0026-Bug-2054387-Qt-drop-removed-gtk-vaapitest-dir.patch
# Firefox 160 replaced nsToolkitShellService with nsShellService.
Patch125:	0027-Bug-2054387-Qt-nsShellService.patch
# DMABufSurface inherits BufferSurface in Firefox 160.
Patch126:	0028-Bug-2054387-Qt-build-BufferSurface.patch
# Qt's compositor protocol includes CleanupResources, same as GTK.
Patch127:	0029-Bug-2054387-Qt-headless-CleanupResources.patch
# Firefox 160 removed NativeMenu::Observer. Qt Vulkan video needs libdrm includes.
Patch128:	0030-Bug-2054387-Qt-native-menu-and-libdrm.patch
# Firefox 160 widget API updates and mozdrm symbols for Vulkan video.
Patch129:	0031-Bug-2054387-Qt-firefox-160-widget-apis.patch
# System cairo for desktop font options, and ShowAlertWithCallbacks.
Patch130:	0032-Bug-2054387-Qt-system-cairo-and-alert-callbacks.patch
# Firefox 160 folded vaapitest into `gfxtest vaapi`.
Patch131:	0033-Bug-2054387-Qt-probe-VAAPI-with-gfxtest.patch
# Wayland app id must be a desktop file whose Icon= exists, or the panel
# button is an empty square.
Patch132:	0034-Bug-2054387-Qt-panel-icon-desktop-id.patch
# Fractional DPR was stepping cached tiles by one pixel (video and captions).
Patch133:	0035-Bug-2054387-Qt-quantize-device-pixel-snaps.patch
# 1/128px still let an app-unit of error flip a half-pixel tie, and caption
# rects plus glyph pens were still rounded raw.
Patch134:	0036-Bug-2054387-Qt-stabilize-fractional-device-snaps.patch
# Quad coverage still raw-rounded an edge an ulp off n+0.5, so a keystroke
# redraw could step the search box by one pixel.
Patch135:	0037-Bug-2054387-Qt-stabilize-quad-device-edge-snaps.patch
# 1/8px moved the rounding cliff to n+0.4375, so a one-app-unit wobble
# stepped the search box and captions by a pixel on every redraw.
Patch136:	0038-Bug-2054387-Qt-narrow-device-snap-quantum.patch
# 1/128px still lets a real app-unit step cross n+0.5 or the glyph
# subpixel boundary. Hold the previous pixel within 0.05 device px.
Patch137:	0039-Bug-2054387-Qt-hysteresis-device-pixel-snaps.patch
# A cached tile does not re-snap its glyphs. Video playback still builds a
# frame every vsync, and an 8-frame slot window forgot the title pen between
# redraws. Keep the slots while their scroll group stays in the tree.
Patch138:	0040-Bug-2054387-Qt-keep-device-snap-across-cached-tiles.patch
# The video blit was rounded again on the draw thread, which has no snap
# memory, and an indirect quad's task origin was still a stateless round.
# The picture and the controls drawn on it stepped one pixel while the
# page around them stayed.
Patch139:	0041-Bug-2054387-Qt-stick-video-and-overlay-placement.patch
# The compositor offset was keyed by a spatial-node index. A live page
# rebuilds that index every scene, so the next frame rounds with no
# history and a value near n+0.5 steps the slice by a pixel.
Patch140:	0042-Bug-2054387-Qt-stick-compositor-offsets-across-rebuilds.patch
# 0042 keyed every compositor offset by layout origin. Elements that share
# an origin or a device-pixel column shared one pixel, so the title and the
# comments stepped with the video. Keep a per-node id across scene rebuilds.
Patch141:	0043-Bug-2054387-Qt-keep-compositor-snap-per-node.patch
# Partial presents at DPR 1.5 rounded device damage to DIP and back. A
# one-pixel change in that rect translated the whole player. Copy the
# device pixels 1:1.
Patch142:	0044-Bug-2054387-Qt-partial-present-device-blit.patch
# Qt forwards every mouse event to the active popup and this widget ignored
# it, so Gecko dispatched the click twice. The synthesized click landed on
# the page, and the tab close button did nothing while the hover preview
# was open. Ignore events the popup does not accept, and roll popups up
# the way GTK does.
Patch143:	0045-Bug-2054387-Qt-do-not-double-dispatch-popup-mouse.patch
# Thunderbird-only. These touch comm/mail and must not be copied onto Firefox.
Patch144:	0016-Bug-2054387-Thunderbird-Qt-shell-service-and-themes.patch
Patch145:	0046-Bug-2054387-Thunderbird-thread-pane-stable-row-heights.patch
# Header-bar colors were snapshotted before QApplication (white on white),
# and the Wayland appmenu protocol hid the in-window menubar with no panel
# applet to replace it. Safe to copy onto Firefox.
Patch146:	0047-Bug-2054387-Qt-restore-chrome-colors-and-menubar.patch
# Main and secondary windows stole activation from each other. Show() and
# SetFocus(Raise::No) kept calling requestActivate, and during the race
# neither window was isActive(), so both fired xdg-activation until KWin
# died. Closing one window stopped it. Safe to copy onto Firefox.
Patch147:	0048-Bug-2054387-Qt-stop-toplevel-activation-loop.patch
# Ctrl+letter arrived as a C0 control character, so XUL shortcuts such as
# Ctrl+W and Ctrl+Q never matched. Safe to copy onto Firefox.
Patch148:	0049-Bug-2054387-Qt-shortcuts-use-unmodified-key.patch
# Do not prompt to become the default mail client on first launch.
Patch201:	mozilla-thunderbird-default-mailer.patch

BuildRequires:	doxygen
BuildRequires:	gnutar
BuildRequires:	makedepend
BuildRequires:	make
BuildRequires:	glibc-static-devel
BuildRequires:	pkgconfig(python3)
%if %{with system_python}
BuildRequires:	python%{pyver}dist(aiohttp)
BuildRequires:	python%{pyver}dist(attrs)
BuildRequires:	python%{pyver}dist(argparse)
BuildRequires:	python%{pyver}dist(traceback2)
BuildRequires:	python%{pyver}dist(certifi)
BuildRequires:	python%{pyver}dist(cffi)
BuildRequires:	python%{pyver}dist(chardet)
BuildRequires:	python%{pyver}dist(colorama)
BuildRequires:	python%{pyver}dist(distro)
BuildRequires:	python%{pyver}dist(idna)
BuildRequires:	python%{pyver}dist(jsonschema)
BuildRequires:	python%{pyver}dist(multidict)
BuildRequires:	python%{pyver}dist(packaging)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(ply)
BuildRequires:	python%{pyver}dist(pyparsing)
BuildRequires:	python%{pyver}dist(pyrsistent)
BuildRequires:	python%{pyver}dist(requests)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(six)
BuildRequires:	python%{pyver}dist(urllib3)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(yarl)
BuildRequires:	python%{pyver}dist(zipp)
%endif
BuildRequires:	python%{pyver}dist(pyyaml)
BuildRequires:	rootcerts >= 1:20110830.00
BuildRequires:	unzip
BuildRequires:	wget
BuildRequires:	zip
BuildRequires:	pkgconfig(bzip2)
BuildRequires:	pkgconfig(libjpeg)
# Only needed if/when --with-system-harfbuzz is re-enabled (Patch70).
#BuildRequires:	pkgconfig(harfbuzz)
#BuildRequires:	pkgconfig(harfbuzz-subset)
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(dbus-glib-1)
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(libdrm)
BuildRequires:	pkgconfig(gbm)
# kde-appmenu-protocol.c includes wayland-util.h. configure allows
# wayland-client to be missing, and ABF 702917 then failed the compile.
BuildRequires:	pkgconfig(wayland-client)
BuildRequires:	pkgconfig(wayland-egl)
BuildRequires:	pkgconfig(xkbcommon)
BuildRequires:	pkgconfig(libpipewire-0.3)
BuildRequires:	pkgconfig(libspa-0.2)
BuildRequires:	pkgconfig(hunspell)
BuildRequires:	pkgconfig(libffi)
BuildRequires:	pkgconfig(libIDL-2.0)
BuildRequires:	pkgconfig(libnotify)
BuildRequires:	pkgconfig(libpng) >= 1.6.34
BuildRequires:	pkgconfig(libproxy-1.0)
BuildRequires:	pkgconfig(libpulse)
BuildRequires:	pkgconfig(libstartup-notification-1.0)
BuildRequires:	pkgconfig(nspr) >= 4.32.0
BuildRequires:	pkgconfig(nss) >= 3.132
BuildRequires:	pkgconfig(libevent)
BuildRequires:	pkgconfig(icu-uc) >= 78.1
BuildRequires:	pkgconfig(icu-i18n) >= 78.1
BuildRequires:	pkgconfig(libwebp) >= 1.0.2
BuildRequires:	pkgconfig(libwebpdemux) >= 1.0.2
BuildRequires:	pkgconfig(aom) >= 3.0.0
BuildRequires:	pkgconfig(dav1d) >= 1.2.1
BuildRequires:	pkgconfig(ogg)
BuildRequires:	pkgconfig(opus)
BuildRequires:	pkgconfig(libpulse)
BuildRequires:	pkgconfig(theoradec)
BuildRequires:	pkgconfig(vorbis)
BuildRequires:	pkgconfig(vpx)
BuildRequires:	pkgconfig(xinerama)
BuildRequires:	pkgconfig(xscrnsaver)
BuildRequires:	pkgconfig(xt)
BuildRequires:	pkgconfig(zlib)
BuildRequires:	pkgconfig(Qt6Core)
BuildRequires:	pkgconfig(Qt6DBus)
BuildRequires:	pkgconfig(Qt6Gui)
BuildRequires:	pkgconfig(Qt6Widgets)
BuildRequires:	pkgconfig(Qt6OpenGL)
BuildRequires:	pkgconfig(Qt6PrintSupport)
# System cairo for gfxFcPlatformFontList desktop font options (tree cairo is separate).
BuildRequires:	pkgconfig(cairo)
%if !0%{?use_bundled_cbindgen}
BuildRequires:	cbindgen >= 0.29.4
%endif
BuildRequires:	nss-static-devel
BuildRequires:	clang-devel
BuildRequires:	llvm-devel
BuildRequires:	stdc++-static-devel
%ifnarch %mips
%if %{with valgrind}
BuildRequires:	valgrind
BuildRequires:	pkgconfig(valgrind)
%endif
BuildRequires:	yasm >= 1.0.1
BuildRequires:	nasm
%endif
BuildRequires:	rust >= 1.66.0
BuildRequires:	cargo >= 1.66.0
BuildRequires:	nodejs >= 12.22.12
BuildRequires:	pkgconfig(jemalloc)
%if %{with pgo}
BuildRequires:	x11-server-xvfb
%endif
Requires:	mailcap
Requires:	xdg-utils
Suggests:	%{_lib}canberra0

%description
Thunderbird is a full-featured email, RSS, and newsgroup client.
This package is the Qt 6 build (cairo-qt), installed as thunderbird-qt.

# Expand all languages packages.
%{expand:%(\
        for lang in %langlist; do\
                echo "%%{expand:%%(sed -e "s!__LANG__!$lang!g" %{SOURCE13} 2> /dev/null)}";\
        done\
        )
}

%prep
%autosetup -p1 -n thunderbird-%{version}
# Needed as of Firefox 156 and Rust 1.98.1, because build fail with:
# checking for rust host triplet...
# ERROR: Don't know how to translate x86_64-openmandriva-linux-gnu for rustc
# *** Fix above errors and then restart with "./mach build"
# worth to replace sed by patch.
sed -i 's/vendor == "pc"/vendor in ("pc", "openmandriva")/' \
    build/moz.configure/rust.configure
%if 0
# NOT YET, needs more work
# Drop the gazillion of internalized ffmpeg copies,
# we want system ffmpeg
rm -rf media/ffvpx/libav{codec,util} dom/media/platforms/ffmpeg/ffmpeg* dom/media/platforms/ffmpeg/libav*
%endif

# We trust our toolchain. More than we trust hardcodes copied from
# whatever someone found on a prehistoric brokenbuntu box.
for i in security/sandbox/chromium/sandbox/linux/system_headers/*_linux_syscalls.h; do
    echo '#include <asm/unistd.h>' >$i
done

echo -n "%google_api_key" > google-api-key
echo -n "%google_default_client_id %google_default_client_secret" > google-oauth-api-key
echo -n "%mozilla_api_key" > mozilla-api-key

export MOZCONFIG=$(pwd)/mozconfig

if [ $(getconf _NPROCESSORS_ONLN) -le 16 ]; then
    export SMP_FLAGS="%{_smp_mflags}"
else
    export SMP_FLAGS="-j 16"
fi

cat << EOF > $MOZCONFIG
ac_add_options --target="%{_target_platform}"
ac_add_options --host="%{_host}"
ac_add_options --prefix="%{_prefix}"
ac_add_options --libdir="%{_libdir}"
mk_add_options MOZILLA_OFFICIAL=1
mk_add_options BUILD_OFFICIAL=1
# mach's job count comes from mk_add_options. A shell export is ignored,
# so cargo used every core (NUM_JOBS=32 on the x86_64 PGO build) and the
# OOM killer killed force-cargo-library-build (ABF 684003).
mk_add_options MOZ_MAKE_FLAGS="$SMP_FLAGS"
# MOZ_SERVICES_SYNC is a project_flag. Thunderbird 162 accepts it only from
# imply_option, and comm/mail leaves Sync off until its servers exist.
# Exporting it makes configure abort (ABF 703202).
export TAR=gtar
export PYTHON3=%build_py
mk_add_options MOZ_OBJDIR=@TOPSRCDIR@/obj
ac_add_options --enable-application=comm/mail
ac_add_options --enable-default-toolkit=cairo-qt
ac_add_options --with-mozilla-api-keyfile=$(pwd)/mozilla-api-key
ac_add_options --with-google-location-service-api-keyfile=$(pwd)/google-api-key
ac_add_options --with-google-safebrowsing-api-keyfile=$(pwd)/google-api-key
ac_add_options --enable-release
ac_add_options --update-channel=%{update_channel}
ac_add_options --enable-update-channel=%{update_channel}
ac_add_options --with-distribution-id=org.openmandriva
ac_add_options --enable-optimize="-O3"
# Distro builds use system toolchains and libraries, not mach bootstrap
# sysroots (which reject --with-system-nspr/nss among others).
ac_add_options --disable-bootstrap
ac_add_options --with-system-nspr
ac_add_options --with-system-nss
ac_add_options --with-system-zlib
ac_add_options --enable-necko-wifi
ac_add_options --with-system-libevent
ac_add_options --with-system-icu
ac_add_options --with-system-libvpx
ac_add_options --with-system-webp
ac_add_options --with-system-av1
ac_add_options --with-system-pipewire
ac_add_options --with-system-gbm
ac_add_options --with-system-libdrm
ac_add_options --with-system-pixman
ac_add_options --disable-updater
ac_add_options --disable-tests
ac_add_options --disable-debug
ac_add_options --disable-debug-symbols
ac_add_options --enable-official-branding
ac_add_options --enable-libproxy
ac_add_options --with-system-jpeg
ac_add_options --with-system-png
# System HarfBuzz deferred (visibility/link issues with -fvisibility=hidden).
#ac_add_options --with-system-harfbuzz
ac_add_options --enable-jemalloc
ac_add_options --enable-replace-malloc
ac_add_options --disable-crashreporter
ac_add_options --enable-pulseaudio
ac_add_options --enable-webrtc
ac_add_options --with-system-ffi
ac_add_options --with-unsigned-addon-scopes=app,system
ac_add_options --allow-addon-sideload
ac_add_options --without-wasm-sandboxed-libraries
%ifarch %{aarch64}
# doesnt seem to compile
#ac_add_options --enable-rust-simd
%endif
%ifarch %{arm}
ac_add_options --enable-skia
ac_add_options --disable-webrtc
ac_add_options --disable-elf-hack
%endif
%if %{with valgrind}
ac_add_options --with-valgrind
%endif
export LLVM_PROFDATA="llvm-profdata"
export AR="llvm-ar"
export NM="llvm-nm"
export RANLIB="llvm-ranlib"
# (tpg) use LLD if build with LLVM/clang
ac_add_options --enable-linker=lld
%if %{with pgo}
ac_add_options MOZ_PGO=1
%endif
ac_add_options --disable-lto

# We don't care about binary compatibility
# with prehistoric libstdc++ versions. No need
# to bloat things
unset MOZ_STDCXX_COMPAT
EOF

%build
%global optflags %{optflags} -g0

%global optflags %{optflags} -Wno-error=c++11-narrowing-const-reference 
%global optflags %{optflags} -Qunused-arguments -g0 -fno-lto

#(tpg) do not use serverbuild or serverbuild_hardened macros
# because compile will fail of missing -fPIC  :)
%set_build_flags

%if 0%{?use_bundled_cbindgen}
mkdir -p my_rust_vendor
cd my_rust_vendor
%{__tar} xf %{SOURCE2}
mkdir -p .cargo
cat > .cargo/config <<EOL
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "$(pwd)"
EOL

# cargo 1.100 honors cbindgen's Cargo.lock (clap 4.5.41). The vendored
# crate has an empty [workspace] so it does not join Firefox's workspace.
env CARGO_HOME=.cargo cargo install --path cbindgen --locked --offline
export PATH=$(pwd)/.cargo/bin:$PATH
cd -
%endif

export MOZ_NOSPAM=1
export MACH_NO_WRITE_TIMES=1
# CPython 3.15 enables its experimental JIT by default. That JIT
# segfaults in mozpack JarStruct while packager.py writes omni.ja
# (ABF 682552 and 682553, _PyJIT_Entry). PYTHON_JIT=0 turns it off.
# Passing -X jit=0 does not: unknown -X options stay enabled.
#export PYTHON_JIT=0
export LDFLAGS="${LDFLAGS:+$LDFLAGS }%{build_ldflags} -Wl,--no-keep-memory"
export RUSTFLAGS="-Cdebuginfo=0"

# (tpg) re-use already existing user profile
export MOZ_ALLOW_DOWNGRADE=1

%if %{with system_python}
# FIXME We should enable system python, but need to sort out dependencies
# Current status: builds locally on developer boxes, but fails inside abf
# (tpg) use system python
export MACH_USE_SYSTEM_PYTHON=1
# FF seems to always sees its own in-tree stuff before system versions.
# Remove obsolete bits and pieces that don't actually work with system
# bits it does try to use...
rm -rf third_party/python/{aiohttp,colorama,jsonschema,multidict,pip,pip_tools,ply,pyrsistent,setuptools,wheel,yarl,zipp}
%endif

export MOZCONFIG=$(pwd)/mozconfig
cat $MOZCONFIG

%if %{with pgo}
set -o pipefail
QT_QPA_PLATFORM=xcb GDK_BACKEND=x11 xvfb-run %build_py ./mach build -v  2>&1 | cat -
%else
%build_py ./mach build -v
%endif

%install
# The build script's environment does not carry into this script.

if [ -d obj/comm/mail/installer ]; then
	make -C obj/comm/mail/installer STRIP=/bin/true MOZ_PKG_FATAL_WARNINGS=0
else
	echo "no mail installer in obj/comm/mail/installer" >&2
	exit 1
fi

mkdir -p %{buildroot}%{mozillalibdir}
if [ -d obj/dist/thunderbird ]; then
	cp -a obj/dist/thunderbird/. %{buildroot}%{mozillalibdir}/
else
	echo "staged tree missing under obj/dist/thunderbird" >&2
	ls -la obj/dist >&2 || true
	exit 1
fi

mkdir -p %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/thunderbird-qt <<'EOF'
#!/bin/sh
# Do not create a new profile on each upgrade.
export MOZ_LEGACY_PROFILES=1
# Wayland app id. Must match %{name}.desktop (Icon=%{name}).
export MOZ_DESKTOP_FILE_NAME=%{name}

if [ "${XDG_SESSION_TYPE:-}" = wayland ]; then
	export MOZ_ENABLE_WAYLAND=1
else
	export MOZ_DISABLE_WAYLAND=1
fi
exec %{mozillalibdir}/thunderbird "$@"
EOF
chmod +x %{buildroot}%{_bindir}/thunderbird-qt

mkdir -p %{buildroot}%{_datadir}/applications
install -m 644 %{SOURCE4} %{buildroot}%{_datadir}/applications/%{name}.desktop

# Official branding PNGs. Install every size ourselves; the mail packager
# does not publish all of them under chrome/icons/default.
mkdir -p %{buildroot}%{mozillalibdir}/chrome/icons/default
for i in 16 22 24 32 48 64 128 256; do
	install -m 644 comm/mail/branding/thunderbird/default$i.png \
		%{buildroot}%{mozillalibdir}/chrome/icons/default/default$i.png
	mkdir -p %{buildroot}%{_iconsdir}/hicolor/"$i"x"$i"/apps
	ln -sf %{mozillalibdir}/chrome/icons/default/default$i.png \
		%{buildroot}%{_iconsdir}/hicolor/"$i"x"$i"/apps/%{name}.png
done
mkdir -p %{buildroot}{%{_liconsdir},%{_iconsdir},%{_miconsdir}}
ln -sf %{mozillalibdir}/chrome/icons/default/default48.png %{buildroot}%{_liconsdir}/%{name}.png
ln -sf %{mozillalibdir}/chrome/icons/default/default32.png %{buildroot}%{_iconsdir}/%{name}.png
ln -sf %{mozillalibdir}/chrome/icons/default/default16.png %{buildroot}%{_miconsdir}/%{name}.png

rm -f %{buildroot}%{mozillalibdir}/README.txt
rm -f %{buildroot}%{mozillalibdir}/removed-files
rm -f %{buildroot}%{mozillalibdir}/precomplete

mkdir -p %{buildroot}%{mozillalibdir}/defaults/pref
sed -e 's,THUNDERBIRD_RPM_VR,%{version}-%{release},g;' \
	-e 's,THUNDERBIRD_VENDOR_COMMENT,%{distro_release},g;' \
	%{SOURCE12} > %{buildroot}%{mozillalibdir}/defaults/pref/all-omv.js

rm -rf %{buildroot}%{mozillalibdir}/dictionaries
ln -s %{_datadir}/dict/mozilla/ %{buildroot}%{mozillalibdir}/dictionaries

# Convert rpm macros to bash variables
%{expand:%(for lang in %{langlist}; do echo "language_$lang=%%{language_$lang}"; done)}

mkdir -p %{buildroot}%{tb_langdir}
for lang in %{langlist}; do
	language="language_$lang"
	language=${!language}
	cp %{_sourcedir}/${language}.xpi %{buildroot}%{tb_langdir}/langpack-${language}@thunderbird.mozilla.org.xpi
done

%pre
if [ "$1" = 2 ]; then
	if [ -d %{mozillalibdir}/dictionaries ]; then
		rm -rf %{mozillalibdir}/dictionaries
	fi
fi

%files
%{_bindir}/%{name}
%{_iconsdir}/hicolor/*/apps/%{name}.png
%{_miconsdir}/%{name}.png
%{_iconsdir}/%{name}.png
%{_liconsdir}/%{name}.png
%{_datadir}/applications/%{name}.desktop
%{mozillalibdir}
%dir %{_datadir}/mozilla
%dir %{_datadir}/mozilla/extensions
%dir %{tb_langdir}
