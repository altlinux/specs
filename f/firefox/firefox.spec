%define _unpackaged_files_terminate_build 1
%set_verify_elf_method relaxed

%ifndef build_parallel_jobs
%global build_parallel_jobs %__nprocs
%endif

%define gst_version   1.0
%define nspr_version  4.35
%define nss_version   3.98
%define rust_version  1.90.0
%define cargo_version 1.90.0
%define llvm_version  21.1

Name: firefox
Version: 162.0.2
Release: alt1

Summary: Fast, private and secure web browser
Summary(ru_RU.UTF-8): Быстрый, приватный и безопасный браузер
License: MPL-2.0
Group: Networking/WWW
URL: https://www.firefox.com
VCS: https://github.com/mozilla-firefox/firefox
# Hang up on build browser/components/about
# i586: hasher-privd: parent: handle_io:
# idle time limit (3600 seconds) exceeded.
ExcludeArch: ppc64le i586

Source0: %name-%version.tar
Source1: firefox.cpp
Source2: firefox.desktop
Source3: firefox-mozconfig
Source4: firefox-prefs.js
Source5: firefox-privacy-prefs.js
Source6: distribution.ini
Source7: firefox-search-provider.ini
Source8: firefox-l10n.txt
Source9: l10n.tar
Patch: %name-%version-alt.patch

Provides: webclient
Provides: firefox-ru = %EVR
Provides: firefox-uk = %EVR
Provides: firefox-kk = %EVR
Provides: firefox-wayland = %EVR
Requires: mozilla-common
# ALT#30732
Requires: gst-plugins-ugly%gst_version
Requires: libnspr >= %nspr_version
Requires: libnss >= %nss_version
Obsoletes: firefox-ru <= 70.0.1
Obsoletes: firefox-uk <= 70.0.1
Obsoletes: firefox-kk <= 70.0.1
Obsoletes: firefox-wayland <= 104.0.2

BuildRequires(pre): mozilla-common-devel
BuildRequires(pre): rpm-build-firefox
BuildRequires(pre): browser-plugins-npapi-devel
BuildRequires: clang%llvm_version
BuildRequires: clang%llvm_version-devel
BuildRequires: llvm%llvm_version-devel
BuildRequires: lld%llvm_version-devel
BuildRequires: libstdc++-devel
BuildRequires: glibc-kernheaders-generic
BuildRequires: rpm-macros-alternatives
BuildRequires: rust >= %rust_version
BuildRequires: rust-cargo >= %cargo_version
BuildRequires: cbindgen
BuildRequires: node
BuildRequires: nasm yasm
BuildRequires: zip unzip
BuildRequires: libshell
BuildRequires: libwireless-devel
BuildRequires: libnss-devel-static
BuildRequires: xorg-cf-files chrpath alternatives
BuildRequires: gstreamer%gst_version-devel gst-plugins%gst_version-devel
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(aom)
BuildRequires: pkgconfig(bzip2)
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(dav1d)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(dbus-glib-1)
BuildRequires: pkgconfig(dri)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(graphite2)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(harfbuzz-subset)
BuildRequires: pkgconfig(hunspell)
BuildRequires: pkgconfig(icu-i18n)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libevent)
BuildRequires: pkgconfig(libffi)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libnotify)
BuildRequires: pkgconfig(libproxy-1.0)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libstartup-notification-1.0)
BuildRequires: pkgconfig(nspr) >= %nspr_version
BuildRequires: pkgconfig(nss) >= %nss_version
BuildRequires: pkgconfig(opus)
BuildRequires: pkgconfig(pixman-1)
BuildRequires: pkgconfig(vpx)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xcomposite)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xdamage)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xft)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(xscrnsaver)
BuildRequires: pkgconfig(xt)
BuildRequires: pkgconfig(xtst)
BuildRequires: pkgconfig(zlib)
# Python requires
BuildRequires: /dev/shm
BuildRequires: python3-base
BuildRequires: python3(click)
BuildRequires: python3(curses)
BuildRequires: python3(hamcrest)
BuildRequires: python3(pip)
BuildRequires: python3(setuptools)
BuildRequires: python3(sqlite3)
BuildRequires: python3(typing_extensions)
# Rust requires
BuildRequires: /proc

%description
Mozilla Firefox is an open-source web browser, designed
for standards compliance, performance and portability.

%description -l ru_RU.UTF-8
Mozilla Firefox - это веб-браузер с открытым исходным кодом, разработанный
с учетом соответствия стандартам, производительности и переносимости.

%package config-privacy
Summary:	Firefox configuration with the paranoid privacy settings
Group:		System/Configuration/Networking

Requires: %name

%description config-privacy
Settings disable:
* obsolete ssl protocols;
* safebrowsing, trackingprotection and other requests to third-party services;
* telemetry;
* webrtc;
* the social features;
* dns and network predictors/prefetch;
* and some more...

Most likely you don't need to use this package.

%prep
%setup -a 9
%autopatch -p1

for strings in browser/components/genai/alt-l10n/*.ftl; do
	loc=${strings##*/}
	cat "$strings" >> "l10n/${loc%.ftl}/browser/browser/genai.ftl"
done

cp -f %SOURCE3 .mozconfig

tee -a .mozconfig <<'EOF'
ac_add_options --prefix="%_prefix"
ac_add_options --libdir="%_libdir"
ac_add_options --enable-linker=lld
%ifnarch armh
ac_add_options --enable-lto=thin
%endif
%ifarch armh
ac_add_options --disable-webrtc
%endif
%ifarch armh x86_64
ac_add_options --disable-elf-hack
%endif
%ifarch armh
ac_add_options --enable-strip
ac_add_options --enable-install-strip
ac_add_options --disable-rust-debug
ac_add_options --disable-debug-symbols
%else
ac_add_options --disable-strip
ac_add_options --disable-install-strip
%endif
mk_add_options MOZ_MAKE_FLAGS="-j%build_parallel_jobs --no-print-directory"
EOF

find third_party \
	-type f \( -name '*.so' -o -name '*.o' -o -name '*.a' \) \
	-delete

# Error: relocation R_386_GOTOFF against undefined hidden symbol
# `tabs_4d51_TabsBridgedEngine_reset' can not be used when making a shared
# object
# https://bugzilla.mozilla.org/show_bug.cgi?id=1805809
%ifarch armh
find toolkit/components/uniffi-js -type f |
	xargs sed -ri.poff 's,_4d51_,_1c79_,g'
%endif

rm -rf -- obj-x86_64-pc-linux-gnu
rm -rf -- third_party/python/setuptools/setuptools*
rm -rf -- third_party/python/click/click*

%build
%add_findprov_lib_path %firefox_prefix

export MOZ_BUILD_APP=browser
export MOZ_CHROME_MULTILOCALE="$(tr '\n' ' ' < %SOURCE8)"

MOZ_OPT_FLAGS=()

MOZ_OPT_FLAGS+=( -pipe -O2 )
%ifarch armh
MOZ_OPT_FLAGS+=( -march=armv7-a -mthumb )
%endif

# PIE, full relro
MOZ_OPT_FLAGS+=( -DPIC -fPIC -Wl,-z,relro -Wl,-z,now )

# Add fake RPATH
rpath="/$(printf %%s '%firefox_prefix' |tr '[:print:]' '_')"
MOZ_OPT_FLAGS+=( "-Wl,-rpath,$rpath" )

MOZ_OPT_FLAGS+=( -Wno-unused-command-line-argument )

export CFLAGS="${MOZ_OPT_FLAGS[*]}"
export CXXFLAGS="${MOZ_OPT_FLAGS[*]}"

export MOZ_PARALLEL_BUILD=%build_parallel_jobs
export CC="clang"
export CXX="clang++"
export AR="llvm-ar"
export NM="llvm-nm"
export RANLIB="llvm-ranlib"
export LLVM_PROFDATA="llvm-profdata"
export ALTWRAP_LLVM_VERSION="%llvm_version"
export RUST_BACKTRACE=1
export LIBIDL_CONFIG=/usr/bin/libIDL-config-2
export SHELL=/bin/sh

# It is necessary to disable the generation of debugging
# information in order to avoid the "LLVM ERROR: out of memory".
%ifarch %ix86
export MOZ_DEBUG_FLAGS="-g0"
%endif
%ifarch armh %ix86
export RUSTFLAGS="-Clink-args=-fPIC -Cdebuginfo=0"
%else
export RUSTFLAGS="-Clink-args=-fPIC -Cdebuginfo=2"
%endif

export srcdir="$PWD"
export MOZBUILD_STATE_PATH="$srcdir/mozbuild"
export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=system

# Closes: https://bugzilla.altlinux.org/53117
# Closes: https://bugzilla.altlinux.org/52594
export MOZ_APP_REMOTINGNAME="firefox"

python3 ./mach build

while read -r loc; do
	python3 ./mach build chrome-$loc
done < %SOURCE8

make -C objdir/browser/installer multilocale.txt

$CXX $CXXFLAGS \
	-Wall -Wextra \
	-DMOZ_PLUGIN_PATH=\"%browser_plugins_path\" \
	-DMOZ_PROGRAM=\"%firefox_prefix/firefox\" \
	-DMOZ_DIST_BIN=\"%firefox_prefix\"\
	%SOURCE1 -o firefox

%install
export SHELL=/bin/sh
export MOZ_CHROME_MULTILOCALE="$(tr '\n' ' ' < %SOURCE8)"

mkdir -p \
	%buildroot/%mozilla_arch_extdir/%firefox_cid \
	%buildroot/%mozilla_noarch_extdir/%firefox_cid \
	#

make -C objdir \
	DESTDIR=%buildroot \
	INSTALL="/bin/install -p" \
	mozappdir=%firefox_prefix \
	libdir=%_libdir \
	install

# install altlinux-specific configuration
install -D -m 644 %SOURCE4 %buildroot/%firefox_prefix/browser/defaults/preferences/all-altlinux.js
install -D -m 644 %SOURCE5 %buildroot/%_sysconfdir/firefox/defaults/pref/all-privacy.js

sed -i \
	-e 's#@VERSION@#%{version}#g' \
	%buildroot/%_sysconfdir/firefox/defaults/pref/all-privacy.js

cat > %buildroot/%firefox_prefix/browser/defaults/preferences/firefox-l10n.js <<EOF
pref("intl.locale.matchOS", true);
pref("intl.locale.requested", "");
pref("general.useragent.locale", "chrome://global/locale/intl.properties");
EOF

# icons
for s in 16 22 24 32 48 256; do
	install -D -m 644 \
		browser/branding/official/default$s.png \
		%buildroot/%_iconsdir/hicolor/${s}x${s}/apps/firefox.png
done

# ALT#30572
if [ ! -e "%buildroot/%firefox_prefix/plugins" ]; then
	what="$(relative %browser_plugins_path %firefox_prefix/plugins)"
	ln -s -- "$what" %buildroot/%firefox_prefix/plugins
fi

install -m755 firefox %buildroot/%_bindir/firefox
ln -s firefox %buildroot/%_bindir/firefox-wayland

install -D -m 644 %SOURCE6 \
	%buildroot/%firefox_prefix/distribution/distribution.ini

install -D -m 644 %SOURCE2 \
	%buildroot/%_datadir/applications/firefox.desktop

install -D -m 644 %SOURCE7 \
	%buildroot/%_datadir/gnome-shell/search-providers/firefox-search-provider.ini

# Add alternatives
mkdir -p %buildroot/%_altdir
cat >%buildroot/%_altdir/firefox <<EOF
%_bindir/xbrowser	%_bindir/firefox	200
%_bindir/x-www-browser	%_bindir/firefox	200
EOF

rm -f -- \
	%buildroot/%firefox_prefix/removed-files

# Remove devel files
rm -rf -- \
	%buildroot/%_includedir/%name \
	%buildroot/%_datadir/idl/%name \
	%buildroot/%_libdir/%name-devel \
#

# Add real RPATH
(set +x
	rpath="/$(printf %%s '%firefox_prefix' |tr '[:print:]' '_')"
	find %buildroot -type f |
	while read f; do
		t="$(readlink -ev "$f")"
		file "$t" | fgrep -qs ELF ||
			continue
		chrpath -l "$t" |
			fgrep -qs \
				-e "RPATH=$rpath" \
				-e "RUNPATH=$rpath" ||
			continue
		chrpath -r "%firefox_prefix" "$t"
	done
)

%files
%dir %_sysconfdir/firefox
%dir %_sysconfdir/firefox/defaults
%dir %_sysconfdir/firefox/defaults/pref
%_altdir/firefox
%_bindir/firefox
%_bindir/firefox-wayland
%firefox_prefix
%mozilla_arch_extdir/%firefox_cid
%mozilla_noarch_extdir/%firefox_cid
%_datadir/applications/firefox.desktop
%_datadir/gnome-shell/search-providers/firefox-search-provider.ini
%_iconsdir/hicolor/16x16/apps/firefox.png
%_iconsdir/hicolor/22x22/apps/firefox.png
%_iconsdir/hicolor/24x24/apps/firefox.png
%_iconsdir/hicolor/32x32/apps/firefox.png
%_iconsdir/hicolor/48x48/apps/firefox.png
%_iconsdir/hicolor/256x256/apps/firefox.png

%files config-privacy
%config(noreplace) %_sysconfdir/firefox/defaults/pref/all-privacy.js

%changelog
* Tue Dec 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 162.0.2-alt1
- New version.
- Add GigaChat as a built-in chatbot provider.
- Fix automatic prompt submission to ChatGPT.

* Fri Dec 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 162.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-151049: Invalid pointer in the Layout: Generated Content, Lists, and Counters component

* Fri Dec 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 162.0-alt2
- Fix FTBFS on p11: require typing_extensions for mach.

* Tue Dec 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 162.0-alt1
- New version.
- Fixes:
  + CVE-2026-147061: Privilege escalation due to use-after-free in the Graphics: CanvasWebGL component
  + CVE-2026-147062: Site isolation issue in the Graphics: CanvasWebGL component
  + CVE-2026-147025: Incorrect boundary conditions in the Networking: Cache component
  + CVE-2026-147063: Same-origin policy bypass in the DOM: Navigation component
  + CVE-2026-147026: Uninitialized memory in the Graphics: CanvasWebGL component
  + CVE-2026-147064: Sandbox escape due to incorrect boundary conditions in the XPCOM component
  + CVE-2026-147065: Sandbox escape due to use-after-free in the Places component
  + CVE-2026-147027: Use-after-free in the SVG component
  + CVE-2026-147028: Sandbox escape due to invalid pointer in the Storage: IndexedDB component
  + CVE-2026-147029: Use-after-free in the Layout component
  + CVE-2026-147030: Sandbox escape due to use-after-free in the Networking: Cache component
  + CVE-2026-147066: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-147031: Incorrect boundary conditions in the Web Audio component
  + CVE-2026-147032: Use-after-free in the SVG component
  + CVE-2026-147067: Use-after-free in the JavaScript: GC component
  + CVE-2026-147033: Use-after-free in the JavaScript Engine component
  + CVE-2026-147034: Incorrect boundary conditions in the SVG component
  + CVE-2026-147035: Use-after-free in the Layout: Block and Inline component
  + CVE-2026-147068: Sandbox escape due to use-after-free in the IPC component
  + CVE-2026-147036: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-147037: Incorrect boundary conditions in the Audio/Video component
  + CVE-2026-147069: Use-after-free in the Layout component
  + CVE-2026-147038: Use-after-free in the Layout component
  + CVE-2026-147039: Use-after-free in the DOM: Service Workers component
  + CVE-2026-147040: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-147041: Sandbox escape due to incorrect boundary conditions in the Console component
  + CVE-2026-147042: Frame poisoning in the Layout component
  + CVE-2026-147043: Invalid pointer in the XPConnect component
  + CVE-2026-147044: Invalid pointer in the Layout component
  + CVE-2026-147070: Privilege escalation in the Safe Browsing component
  + CVE-2026-147071: Privilege escalation in the DOM: Navigation component
  + CVE-2026-147045: Sandbox escape in the Graphics: WebRender component
  + CVE-2026-147072: Use-after-free in the JavaScript: GC component
  + CVE-2026-147073: Sandbox escape in the Safe Browsing component
  + CVE-2026-147046: Use-after-free in the Layout component
  + CVE-2026-147047: Sandbox escape due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-147074: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-147048: Use-after-free in the Layout: Grid component
  + CVE-2026-147049: Incorrect boundary conditions in the DOM: Editor component
  + CVE-2026-147075: Use-after-free in the Networking component
  + CVE-2026-147076: Use-after-free in the Layout component
  + CVE-2026-147050: Privilege escalation due to incorrect boundary conditions in the Networking: HTTP component
  + CVE-2026-147051: Use-after-free in the DOM: Navigation component
  + CVE-2026-147052: Incorrect boundary conditions in the Layout component
  + CVE-2026-147077: Invalid pointer in the JavaScript Engine component
  + CVE-2026-147053: Use-after-free in the XSLT component
  + CVE-2026-147054: Privilege escalation in the Networking component
  + CVE-2026-147078: Use-after-free in the Layout component
  + CVE-2026-147055: Sandbox escape due to invalid pointer in the Storage: IndexedDB component
  + CVE-2026-147079: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-147080: Use-after-free in the Graphics: ImageLib component
  + CVE-2026-147056: Use-after-free in the Layout: Images, Video, and HTML Frames component
  + CVE-2026-147057: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-147058: Undefined behavior in the JavaScript Engine: JIT component
  + CVE-2026-147081: Invalid pointer in the SVG component
  + CVE-2026-147082: Incorrect boundary conditions in the JavaScript Engine component
  + CVE-2026-147083: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-147084: Incorrect boundary conditions in the Memory Allocator component
  + CVE-2026-147059: Incorrect boundary conditions in the CSS Parsing and Computation component
  + CVE-2026-147085: Use-after-free in the JavaScript: GC component
  + CVE-2026-147086: Use-after-free in the Networking: HTTP component
  + CVE-2026-147087: Privilege escalation in the Graphics: CanvasWebGL component
  + CVE-2026-147088: Mitigation bypass in the Networking: HTTP component
  + CVE-2026-147089: Sandbox escape in the DOM: Workers component
  + CVE-2026-147090: Privilege escalation in the New Tab Page component
  + CVE-2026-147091: Sandbox escape due to incorrect boundary conditions in the DLL Services component
  + CVE-2026-147092: Privilege escalation in the WebExtensions component
  + CVE-2026-147093: Site isolation issue in the Networking: HTTP component
  + CVE-2026-147094: Privilege escalation due to incorrect boundary conditions in the Audio/Video component
  + CVE-2026-147095: Privilege escalation due to use-after-free in the Machine Learning: On Device component
  + CVE-2026-147096: Information disclosure, site isolation issue in the Networking: Cookies component
  + CVE-2026-147097: Incorrect boundary conditions in the Audio/Video: Playback component
  + CVE-2026-147098: Sandbox escape due to incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-147099: Sandbox escape due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-147100: Incorrect boundary conditions in the DOM: Editor component
  + CVE-2026-147101: Information disclosure in the Machine Learning: Frontend component
  + CVE-2026-147102: Information disclosure in the Crash Reporting component
  + CVE-2026-147103: Information disclosure in the Session Restore component
  + CVE-2026-147104: Information disclosure in the Layout: Form Controls component
  + CVE-2026-147105: Same-origin policy bypass in the Reader Mode component in Firefox for Android
  + CVE-2026-147106: Information disclosure in the Crash Reporting component
  + CVE-2026-147107: Incorrect boundary conditions in the Networking: Cache component
  + CVE-2026-147108: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-147109: Use-after-free in the Audio/Video component
  + CVE-2026-147110: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-147111: Site isolation issue in the DOM: Navigation component
  + CVE-2026-147112: Same-origin policy bypass in the Networking: HTTP component
  + CVE-2026-147113: Site isolation issue in the WebExtensions component
  + CVE-2026-147114: Information disclosure in the Networking: HTTP component
  + CVE-2026-147115: Incorrect boundary conditions, invalid pointer in the WebRTC: Networking component
  + CVE-2026-147116: Use-after-free in the JavaScript Engine component
  + CVE-2026-147060: Use-after-free in the Graphics: WebRender component
  + CVE-2026-147117: Site isolation issue in the Graphics: WebRender component
  + CVE-2026-147118: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-147119: Invalid pointer in the JavaScript Engine component
  + CVE-2026-147120: Frame poisoning in the Layout: Ruby component
  + CVE-2026-147121: Mitigation bypass in the DOM: Web Authentication component
  + CVE-2026-147122: Information disclosure in the Networking: Cookies component
  + CVE-2026-147123: Mitigation bypass in the DOM: Networking component
  + CVE-2026-147124: Mitigation bypass in the DOM: Web Authentication component
  + CVE-2026-147125: Incorrect boundary conditions in the Web Audio component
  + CVE-2026-147126: Race condition in the Networking: Cache component
  + CVE-2026-147127: Race condition in the Networking: Cache component
  + CVE-2026-147128: Information disclosure in the DOM: Push Subscriptions component
  + CVE-2026-147129: Other issue in the DOM: Credential Management component
  + CVE-2026-147130: Mitigation bypass in the CSS Parsing and Computation component
  + CVE-2026-147131: Mitigation bypass in the DOM: Core & HTML component
  + CVE-2026-147132: Mitigation bypass in the DOM: Networking component
  + CVE-2026-147133: Mitigation bypass in the DOM: Security component
  + CVE-2026-147134: Other issue in the CSS Parsing and Computation component
  + CVE-2026-147135: Frame poisoning in the Layout: Flexbox component
  + CVE-2026-147136: Frame poisoning due to invalid pointer in the Layout component
  + CVE-2026-147137: Privilege escalation in the Request Handling component
  + CVE-2026-147138: Denial-of-service in the Networking: HTTP component

* Wed Dec 02 2026 Ajrat Makhmutov <rauty@altlinux.org> 161.0.1-alt1
- New version.

* Tue Nov 24 2026 Ajrat Makhmutov <rauty@altlinux.org> 161.0-alt1
- New version.
- Fixes:
  + CVE-2026-135500: Privilege escalation due to integer overflow in the Graphics: WebGPU component
  + CVE-2026-135501: Sandbox escape due to use-after-free in the Audio/Video: cubeb component
  + CVE-2026-135502: Site isolation issue in the Graphics: WebRender component
  + CVE-2026-135503: Invalid pointer in the DOM: Networking component
  + CVE-2026-135504: Privilege escalation due to use-after-free in the Graphics component
  + CVE-2026-135505: Privilege escalation due to incorrect boundary conditions in the Audio/Video: Playback component
  + CVE-2026-135506: Sandbox escape in the Graphics: Text component
  + CVE-2026-135507: Use-after-free in the Disability Access APIs component
  + CVE-2026-135508: Sandbox escape due to use-after-free in the Graphics component
  + CVE-2026-135509: Sandbox escape due to use-after-free in the Graphics: WebRender component
  + CVE-2026-135510: Sandbox escape in the Networking: HTTP component
  + CVE-2026-135511: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-135512: Use-after-free in the Cycle Collector component
  + CVE-2026-135513: Sandbox escape due to use-after-free in the Networking: HTTP component
  + CVE-2026-135514: Use-after-free in the Cycle Collector component
  + CVE-2026-135515: Incorrect boundary conditions in the Networking: Cache component
  + CVE-2026-135516: Invalid pointer in the Graphics: WebGPU component
  + CVE-2026-135517: Use-after-free in the Networking: Cache component
  + CVE-2026-135518: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-135519: Sandbox escape due to use-after-free in the Networking component
  + CVE-2026-135520: Sandbox escape in the Graphics: CanvasWebGL component
  + CVE-2026-135521: Sandbox escape in the DOM: Navigation component
  + CVE-2026-135522: Incorrect boundary conditions in the Audio/Video: Web Codecs component
  + CVE-2026-135523: Invalid pointer in the Layout: Generated Content, Lists, and Counters component
  + CVE-2026-135524: Use-after-free in the JavaScript Engine component
  + CVE-2026-135525: Sandbox escape due to use-after-free in the Graphics: WebRender component
  + CVE-2026-135526: Use-after-free in the DOM: Networking component
  + CVE-2026-135527: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-135528: Race condition in the Networking: HTTP component
  + CVE-2026-135529: Sandbox escape in the Graphics: Text component
  + CVE-2026-135530: Sandbox escape due to incorrect boundary conditions in the Networking: HTTP component
  + CVE-2026-135531: Privilege escalation due to use-after-free in the Networking: Cache component
  + CVE-2026-135532: Use-after-free in the Networking component
  + CVE-2026-135533: Incorrect boundary conditions in the Layout: Tables component
  + CVE-2026-135534: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-135535: Incorrect boundary conditions in the Graphics: Skia component
  + CVE-2026-135536: Uninitialized memory in the DOM: Editor component
  + CVE-2026-135537: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-135538: Use-after-free in the Graphics: ImageLib component
  + CVE-2026-135539: Use-after-free in the DOM: CSS Object Model component
  + CVE-2026-135540: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-135541: Use-after-free in the XSLT component
  + CVE-2026-135542: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-135543: Invalid pointer in the Networking component
  + CVE-2026-135544: Invalid pointer in the DOM: Navigation component
  + CVE-2026-135545: Invalid pointer in the DOM: Editor component
  + CVE-2026-135546: Privilege escalation due to incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-135547: Sandbox escape due to incorrect boundary conditions in the DOM: Networking component
  + CVE-2026-135548: Use-after-free in the Layout component
  + CVE-2026-135549: Use-after-free in the XSLT component
  + CVE-2026-135550: Invalid pointer in the Audio/Video: Web Codecs component
  + CVE-2026-135551: Use-after-free in the Layout component
  + CVE-2026-135552: Use-after-free in the Graphics: Canvas2D component
  + CVE-2026-135553: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-135554: Use-after-free in the DOM: Navigation component
  + CVE-2026-135555: Use-after-free in the XML component
  + CVE-2026-135556: Invalid pointer in the JavaScript Engine: JIT component
  + CVE-2026-135557: Use-after-free in the JavaScript Engine component
  + CVE-2026-135558: Uninitialized memory in the Graphics: Text component
  + CVE-2026-135559: Spoofing issue in the Address Bar component
  + CVE-2026-135560: Use-after-free in the Gecko Profiler component
  + CVE-2026-135561: Spoofing issue in the Downloads component in Firefox for Android
  + CVE-2026-135562: Site isolation issue in the Networking: Cookies component
  + CVE-2026-135563: Site isolation issue in the Audio/Video component
  + CVE-2026-135564: Mitigation bypass in the Machine Learning: Frontend component
  + CVE-2026-135565: Use-after-free in the Graphics component
  + CVE-2026-135566: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-135567: Incorrect boundary conditions in the Networking: HTTP component
  + CVE-2026-135568: Use-after-free in the Graphics: CanvasWebGL component
  + CVE-2026-135569: Site isolation issue in the PDF Viewer component
  + CVE-2026-135570: Use-after-free in the DOM: Workers component
  + CVE-2026-135571: Sandbox escape due to use-after-free in the Panning and Zooming component
  + CVE-2026-135572: Information disclosure in the DOM: File component
  + CVE-2026-135573: Mitigation bypass in the DOM: Security component
  + CVE-2026-135574: Incorrect boundary conditions in the JavaScript Engine component
  + CVE-2026-135575: Use-after-free in the Cycle Collector component
  + CVE-2026-135576: Sandbox escape in the Marionette component
  + CVE-2026-135577: Site isolation issue in the PDF Viewer component
  + CVE-2026-135578: Sandbox escape due to use-after-free in the Machine Learning: On Device component
  + CVE-2026-135579: Privilege escalation due to incorrect boundary conditions in the Graphics component
  + CVE-2026-135580: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-135581: Use-after-free in the Audio/Video: Playback component
  + CVE-2026-135582: Sandbox escape due to use-after-free in the Networking: HTTP component
  + CVE-2026-135583: Use-after-free in the Networking: DNS component
  + CVE-2026-135584: Race condition in the Graphics component
  + CVE-2026-135585: Use-after-free in the Layout: Scrolling and Overflow component
  + CVE-2026-135586: Side-channel in the Networking: HTTP component
  + CVE-2026-135587: Information disclosure in the DOM: Security component
  + CVE-2026-135588: Use-after-free in the DOM: UI Events & Focus Handling component
  + CVE-2026-135589: Race condition in the WebExtensions component in Firefox for Android
  + CVE-2026-135590: Use-after-free in the Storage: Cache API component
  + CVE-2026-135591: Incorrect boundary conditions in the Widget: Gtk component
  + CVE-2026-135592: Spoofing issue in the Site Permissions component
  + CVE-2026-135593: Incorrect boundary conditions in the Widget component
  + CVE-2026-135594: Spoofing issue in the WebExtensions component in Firefox for Android
  + CVE-2026-135595: Uninitialized memory in the Graphics: CanvasWebGL component
  + CVE-2026-135596: Sandbox escape due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-135597: Sandbox escape due to use-after-free in the DOM: Navigation component
  + CVE-2026-135598: Mitigation bypass in the Networking: HTTP component
  + CVE-2026-135599: Sandbox escape due to use-after-free in the Widget: Gtk component
  + CVE-2026-135600: Use-after-free in the JavaScript Engine component
  + CVE-2026-135601: Other issue in the Enterprise Policies component
  + CVE-2026-135602: Other issue in the Audio/Video: GMP component
  + CVE-2026-135603: Other issue in the Internationalization component
  + CVE-2026-135604: Spoofing issue in the Site Identity component
  + CVE-2026-135605: Mitigation bypass in the Enterprise Policies component
  + CVE-2026-135606: Cryptographic issue in the Security: PSM component
  + CVE-2026-135607: Other issue in the Graphics: WebGPU component
  + CVE-2026-135608: Frame poisoning in the Layout component
  + CVE-2026-135609: Frame poisoning in the DOM: Core & HTML component

* Wed Nov 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0.1-alt1
- New version.
- Update the project URL to https://www.firefox.com.
- Block camera and microphone access in the privacy config (Closes: 45003).

* Fri Nov 13 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0-alt2
- Fix FTBFS with system Pydantic by using system typing_extensions.

* Tue Nov 10 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0-alt1
- New version.
- Fixes:
  + CVE-2026-124852: Incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-124853: Sandbox escape due to incorrect boundary conditions in the Graphics: Text component
  + CVE-2026-124854: Privilege escalation in the DOM: Navigation component
  + CVE-2026-124855: Sandbox escape in the DOM: Navigation component
  + CVE-2026-124856: Incorrect boundary conditions in the Networking: HTTP component
  + CVE-2026-124857: Use-after-free in the Graphics: Canvas2D component
  + CVE-2026-124858: Use-after-free in the DOM: HTML Parser component
  + CVE-2026-124859: Sandbox escape due to incorrect boundary conditions in the Storage: Cache API component
  + CVE-2026-124860: Use-after-free in the Audio/Video component
  + CVE-2026-124861: Sandbox escape due to use-after-free in the Audio/Video: cubeb component
  + CVE-2026-124862: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-124863: Use-after-free in the DOM: HTML Parser component
  + CVE-2026-124864: Sandbox escape due to use-after-free in the DOM: Service Workers component
  + CVE-2026-124865: Use-after-free in the Audio/Video component
  + CVE-2026-124866: Use-after-free in the Layout component
  + CVE-2026-124867: Use-after-free in the DOM: Editor component
  + CVE-2026-124868: Incorrect boundary conditions in the DOM: Core & HTML component
  + CVE-2026-124869: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-124870: Incorrect boundary conditions in the JavaScript: GC component
  + CVE-2026-124871: Use-after-free in the DOM: HTML Parser component
  + CVE-2026-124872: Use-after-free in the Cycle Collector component
  + CVE-2026-124873: Invalid pointer in the DOM: Editor component
  + CVE-2026-124874: Same-origin policy bypass in the Networking: HTTP component
  + CVE-2026-124875: Incorrect boundary conditions in the DOM: CSS Object Model component
  + CVE-2026-124876: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-124877: Use-after-free in the Layout: Positioned component
  + CVE-2026-124878: Use-after-free in the Layout: Positioned component
  + CVE-2026-124879: Invalid pointer in the Networking: Cache component
  + CVE-2026-124880: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-124881: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-124882: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-124883: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-124884: Use-after-free in the JavaScript: GC component
  + CVE-2026-124885: Use-after-free in the Graphics: Text component
  + CVE-2026-124886: Invalid pointer in the Layout: Text and Fonts component
  + CVE-2026-124887: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-124888: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-124889: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-124890: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-124891: Incorrect boundary conditions in the DOM: Selection component
  + CVE-2026-124892: Use-after-free in the JavaScript: GC component
  + CVE-2026-124893: Use-after-free in the DOM: Workers component
  + CVE-2026-124894: Use-after-free in the Networking: Cookies component
  + CVE-2026-124895: Use-after-free in the Storage: localStorage & sessionStorage component
  + CVE-2026-124896: Invalid pointer in the Layout: Text and Fonts component
  + CVE-2026-124897: Use-after-free in the JavaScript: GC component
  + CVE-2026-124898: Use-after-free in the DOM: Editor component
  + CVE-2026-124899: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-124900: Sandbox escape due to use-after-free in the DOM: Service Workers component
  + CVE-2026-124901: Other issue in the Networking: JAR component
  + CVE-2026-124902: Same-origin policy bypass due to race condition in the Audio/Video component
  + CVE-2026-124903: Sandbox escape due to use-after-free in the IPC component
  + CVE-2026-124904: Use-after-free in the SVG component
  + CVE-2026-124905: Sandbox escape in the DOM: Navigation component
  + CVE-2026-124906: Use-after-free in the Graphics: WebRender component
  + CVE-2026-124907: Privilege escalation, sandbox escape due to use-after-free in the Graphics: CanvasWebGL component
  + CVE-2026-124908: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-124909: Information disclosure in the Private Browsing component
  + CVE-2026-124910: Mitigation bypass in the WebExtensions component
  + CVE-2026-124911: Clickjacking issue in the Autofill component in Firefox for Android
  + CVE-2026-124912: Spoofing issue in the DOM: Security component
  + CVE-2026-124913: Site isolation issue in the Networking component
  + CVE-2026-124914: Site isolation issue in the DOM: Navigation component
  + CVE-2026-124915: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-124917: Sandbox escape due to use-after-free in the Widget: Gtk component
  + CVE-2026-124918: Privilege escalation due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-124919: Privilege escalation due to use-after-free in the WebRTC: Networking component
  + CVE-2026-124920: Uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-124921: Sandbox escape in the Graphics: WebGPU component
  + CVE-2026-124922: Use-after-free in the CSS Transitions and Animations component
  + CVE-2026-124923: Sandbox escape in the Agent component
  + CVE-2026-124924: Incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-124925: Information disclosure in the Layout component
  + CVE-2026-124926: Incorrect boundary conditions in the WebRTC component
  + CVE-2026-124927: Site isolation issue in the Graphics: WebRender component
  + CVE-2026-124928: Mitigation bypass in the SVG component
  + CVE-2026-124929: Information disclosure in the Layout: Form Controls component
  + CVE-2026-124930: Information disclosure in the Address Bar component
  + CVE-2026-124931: Same-origin policy bypass in the DOM: Core & HTML component
  + CVE-2026-124932: Use-after-free in the Graphics component
  + CVE-2026-124933: Sandbox escape in the Console component
  + CVE-2026-124934: Spoofing issue in the Security component
  + CVE-2026-124935: Undefined behavior in the WebRTC: Networking component
  + CVE-2026-124936: Spoofing issue in the Address Bar component
  + CVE-2026-124937: Other issue in the Media component in Firefox for Android
  + CVE-2026-124938: Mitigation bypass in the Add-ons Manager component
  + CVE-2026-124939: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-124940: Mitigation bypass in the File Handling component
  + CVE-2026-124941: Information disclosure in the Security: RLBox component
  + CVE-2026-124942: Invalid pointer in the DOM: Streams component
  + CVE-2026-124943: Use-after-free in the Layout component
  + CVE-2026-124944: Information disclosure in the Marionette component
  + CVE-2026-124945: Invalid pointer in the Layout: Text and Fonts component
  + CVE-2026-124946: Invalid pointer in the JavaScript Engine: JIT component
  + CVE-2026-124947: Incorrect boundary conditions in the Graphics component
  + CVE-2026-124948: Incorrect boundary conditions, use-after-free in the Graphics component
  + CVE-2026-124949: Other issue in the SVG component
  + CVE-2026-124950: Same-origin policy bypass in the CSS Parsing and Computation component
  + CVE-2026-124951: Privilege escalation in the Nimbus Desktop Client component

* Tue Nov 03 2026 Ajrat Makhmutov <rauty@altlinux.org> 159.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-120572: Incorrect boundary conditions in the Layout: Block and Inline component

* Tue Oct 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 159.0-alt1
- New version.
- Fixes:
  + CVE-2026-117860: Same-origin policy bypass in the DOM: Navigation component
  + CVE-2026-117861: Sandbox escape in the DOM: Navigation component
  + CVE-2026-117862: Privilege escalation due to incorrect boundary conditions in the Networking component
  + CVE-2026-117863: Information disclosure due to uninitialized memory in the Audio/Video component
  + CVE-2026-117864: Sandbox escape in the Form Manager component
  + CVE-2026-117865: Use-after-free in the JavaScript: GC component
  + CVE-2026-117866: Privilege escalation due to use-after-free in the Graphics: Canvas2D component
  + CVE-2026-117867: Use-after-free in the Layout component
  + CVE-2026-117868: Sandbox escape in the DOM: Networking component
  + CVE-2026-117869: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117870: Use-after-free in the JavaScript Engine component
  + CVE-2026-117871: Invalid pointer in the Graphics component
  + CVE-2026-117872: Use-after-free in the JavaScript: Standard Library component
  + CVE-2026-117873: Incorrect boundary conditions in the Audio/Video: Playback component
  + CVE-2026-118005: Use-after-free in the WebRTC: Signaling component
  + CVE-2026-117874: Use-after-free in the Internationalization component
  + CVE-2026-117875: Use-after-free in the Layout: Scrolling and Overflow component
  + CVE-2026-117876: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-118006: Privilege escalation due to use-after-free in the WebRTC: Signaling component
  + CVE-2026-117877: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-118007: Use-after-free in the JavaScript: GC component
  + CVE-2026-117878: Other issue, use-after-free in the Storage: IndexedDB component
  + CVE-2026-117879: Incorrect boundary conditions in the Layout: Tables component
  + CVE-2026-118008: Privilege escalation in the DOM: Navigation component
  + CVE-2026-117880: Use-after-free in the XML component
  + CVE-2026-118009: Integer overflow, use-after-free in the Graphics: Text component
  + CVE-2026-117881: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117882: Use-after-free in the Layout component
  + CVE-2026-117883: Use-after-free in the DOM: HTML Parser component
  + CVE-2026-117884: Use-after-free in the Networking component
  + CVE-2026-117885: Use-after-free in the Layout: Grid component
  + CVE-2026-117886: Incorrect boundary conditions in the Graphics: Text component
  + CVE-2026-117887: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-118010: Use-after-free in the Disability Access APIs component
  + CVE-2026-117888: Uninitialized memory in the Graphics: Canvas2D component
  + CVE-2026-117889: Incorrect boundary conditions in the JavaScript Engine component
  + CVE-2026-117890: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-117891: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-117892: Privilege escalation due to use-after-free in the WebRTC: Networking component
  + CVE-2026-117893: Incorrect boundary conditions in the Security: PSM component
  + CVE-2026-117894: Incorrect boundary conditions in the WebRTC: Signaling component
  + CVE-2026-117895: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117896: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117897: Incorrect boundary conditions in the Layout: Tables component
  + CVE-2026-117898: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-117899: Use-after-free in the Networking: HTTP component
  + CVE-2026-117900: Use-after-free in the DOM: Editor component
  + CVE-2026-117901: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117902: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-117903: Use-after-free in the Audio/Video component
  + CVE-2026-117904: Use-after-free in the JavaScript: GC component
  + CVE-2026-117905: Use-after-free in the Audio/Video: Playback component
  + CVE-2026-117906: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-117907: Use-after-free in the Networking component
  + CVE-2026-117908: Use-after-free in the Graphics: ImageLib component
  + CVE-2026-117909: Use-after-free in the JavaScript: GC component
  + CVE-2026-117910: Invalid pointer in the JavaScript Engine component
  + CVE-2026-117911: Use-after-free in the Audio/Video: Playback component
  + CVE-2026-117912: Same-origin policy bypass in the CSS Parsing and Computation component
  + CVE-2026-117913: Use-after-free in the SVG component
  + CVE-2026-117914: Use-after-free in the SVG component
  + CVE-2026-117915: Incorrect boundary conditions in the Layout: Block and Inline component
  + CVE-2026-117916: Use-after-free in the XSLT component
  + CVE-2026-117917: Invalid pointer in the Graphics: WebRender component
  + CVE-2026-117918: Use-after-free in the Graphics: Canvas2D component
  + CVE-2026-117919: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117920: Use-after-free in the DOM: HTML Parser component
  + CVE-2026-117921: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-117922: Use-after-free in the Networking: WebSockets component
  + CVE-2026-117923: Use-after-free in the Audio/Video component
  + CVE-2026-117924: Use-after-free in the XSLT component
  + CVE-2026-117925: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117926: Incorrect boundary conditions in the SVG component
  + CVE-2026-117927: Use-after-free in the SVG component
  + CVE-2026-117928: Same-origin policy bypass in the CSS Parsing and Computation component
  + CVE-2026-117929: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117930: Use-after-free in the DOM: Bindings (WebIDL) component
  + CVE-2026-117931: Use-after-free in the DOM: Events component
  + CVE-2026-117932: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117933: Frame poisoning in the CSS Parsing and Computation component
  + CVE-2026-117934: Use-after-free in the Layout component
  + CVE-2026-118011: Frame poisoning in the CSS Parsing and Computation component
  + CVE-2026-118012: Use-after-free in the DOM: Animation component
  + CVE-2026-117935: Use-after-free in the DOM: Bindings (WebIDL) component
  + CVE-2026-117936: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117937: Invalid pointer in the JavaScript Engine component
  + CVE-2026-117938: Use-after-free in the Layout component
  + CVE-2026-117939: Use-after-free in the XML component
  + CVE-2026-117940: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-118013: Use-after-free in the Layout: Images, Video, and HTML Frames component
  + CVE-2026-117941: Use-after-free in the DOM: CSS Object Model component
  + CVE-2026-117942: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-118014: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-117943: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117944: Use-after-free in the Layout component
  + CVE-2026-118015: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117945: Incorrect boundary conditions in the XML component
  + CVE-2026-118016: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117946: Incorrect boundary conditions in the JavaScript Engine component
  + CVE-2026-117947: Use-after-free in the XML component
  + CVE-2026-117948: Use-after-free in the SVG component
  + CVE-2026-117949: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117950: Incorrect boundary conditions in the DOM: Core & HTML component
  + CVE-2026-117951: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117952: Uninitialized memory in the Networking component
  + CVE-2026-117953: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-118017: Use-after-free in the SVG component
  + CVE-2026-117954: Use-after-free in the Layout: Positioned component
  + CVE-2026-118018: Spoofing issue in the Downloads component in Firefox for Android
  + CVE-2026-118019: Race condition, use-after-free in the DOM: File component
  + CVE-2026-117955: JIT miscompilation in the JavaScript: WebAssembly component
  + CVE-2026-100801: Privilege escalation in the DLL Services component
  + CVE-2026-117956: Invalid pointer in the Nimbus Desktop Client component
  + CVE-2026-117957: Cryptographic issue in the WebRTC: Networking component
  + CVE-2026-117958: Site isolation issue in the Networking: HTTP component
  + CVE-2026-117959: Site isolation issue in the DOM: Service Workers component
  + CVE-2026-117960: Spoofing issue in the DOM: Core & HTML component
  + CVE-2026-117961: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-117962: Sandbox escape due to incorrect boundary conditions in the Storage: Quota Manager component
  + CVE-2026-117963: Incorrect boundary conditions in the DOM: Service Workers component
  + CVE-2026-117964: Use-after-free in the Panning and Zooming component
  + CVE-2026-117965: Same-origin policy bypass in the Address Bar component
  + CVE-2026-117966: Site isolation issue in the Networking: HTTP component
  + CVE-2026-117967: Mitigation bypass in the DOM: Security component
  + CVE-2026-118020: Use-after-free in the Layout component
  + CVE-2026-117968: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-117969: Invalid pointer in the JavaScript Engine: JIT component
  + CVE-2026-117970: Race condition in the Disability Access APIs component
  + CVE-2026-117971: Sandbox escape due to use-after-free in the Print Preview component
  + CVE-2026-117972: Use-after-free in the Graphics component
  + CVE-2026-118021: Sandbox escape due to use-after-free in the XPCOM component
  + CVE-2026-117973: Use-after-free in the Networking: DNS component
  + CVE-2026-117974: Use-after-free in the XML component
  + CVE-2026-117975: Sandbox escape due to invalid pointer in the Graphics: WebRender component
  + CVE-2026-117976: Site isolation issue in the DOM: Navigation component
  + CVE-2026-117977: Other issue in the Console component
  + CVE-2026-117978: Incorrect boundary conditions in the Graphics component
  + CVE-2026-117979: Incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-117980: Use-after-free in the Graphics component
  + CVE-2026-117981: Privilege escalation in the Toolkit component
  + CVE-2026-117982: Invalid pointer in the JavaScript Engine: JIT component
  + CVE-2026-117983: Use-after-free in the Graphics component
  + CVE-2026-118022: Sandbox escape due to use-after-free in the Disability Access APIs component
  + CVE-2026-117984: Incorrect boundary conditions in the Layout: Scrolling and Overflow component
  + CVE-2026-117985: Sandbox escape due to use-after-free in the Graphics component
  + CVE-2026-117986: Use-after-free in the Graphics component
  + CVE-2026-117987: Use-after-free in the Graphics component
  + CVE-2026-117988: Sandbox escape due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-117989: Use-after-free in the Graphics component
  + CVE-2026-118023: Sandbox escape due to use-after-free in the Graphics: WebRender component
  + CVE-2026-117990: Sandbox escape due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-117991: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-117992: Information disclosure in the CSS Parsing and Computation component
  + CVE-2026-117993: Integer overflow in the Graphics: Text component
  + CVE-2026-117994: Use-after-free in the JavaScript: GC component
  + CVE-2026-117995: Privilege escalation in the DOM: UI Events & Focus Handling component
  + CVE-2026-117996: Incorrect boundary conditions in the WebRTC component
  + CVE-2026-117997: Sandbox escape due to use-after-free in the Widget component
  + CVE-2026-118024: Use-after-free in the Graphics: Text component
  + CVE-2026-118025: Other issue in the SVG component
  + CVE-2026-117998: Mitigation bypass in the DOM: Push Subscriptions component
  + CVE-2026-117999: Race condition in the IPC component
  + CVE-2026-118000: Information disclosure in the Networking: HTTP component
  + CVE-2026-118002: Information disclosure due to race condition in the Networking component
  + CVE-2026-118003: Information disclosure in the Networking: DNS component
  + CVE-2026-118026: Invalid pointer in the JavaScript: GC component
  + CVE-2026-118004: Incorrect boundary conditions in the CSS Transitions and Animations component

* Tue Oct 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 158.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-113399: Incorrect boundary conditions in the SVG component
  + CVE-2026-113470: Cryptographic issue in the Security Block-lists, Allow-lists, and other State component
  + CVE-2026-113400: Uninitialized memory in the Audio/Video: cubeb component
  + CVE-2026-113401: Denial-of-service in the PDF Viewer component

* Tue Oct 13 2026 Ajrat Makhmutov <rauty@altlinux.org> 158.0-alt1
- New version.
- Fixes:
  + CVE-2026-109704: Privilege escalation in the Application Update component
  + CVE-2026-109705: Sandbox escape, site isolation issue due to incorrect boundary conditions, use-after-free in the Networking component
  + CVE-2026-109706: Use-after-free in the Storage: IndexedDB component
  + CVE-2026-109707: Sandbox escape due to use-after-free in the Networking component
  + CVE-2026-109708: Sandbox escape due to incorrect boundary conditions in the Networking component
  + CVE-2026-109709: Information disclosure, privilege escalation in the Security: Process Sandboxing component
  + CVE-2026-109710: Use-after-free in the Graphics: Text component
  + CVE-2026-109711: Use-after-free in the Graphics: Canvas2D component
  + CVE-2026-109712: Sandbox escape due to uninitialized memory in the Graphics component
  + CVE-2026-109713: Use-after-free in the Crash Reporting component
  + CVE-2026-109714: Incorrect boundary conditions in the Layout component
  + CVE-2026-109715: Incorrect boundary conditions in the JavaScript Engine component
  + CVE-2026-109716: Incorrect boundary conditions in the JavaScript Engine component
  + CVE-2026-109717: Use-after-free in the DOM: Bindings (WebIDL) component
  + CVE-2026-109718: Use-after-free in the XML component
  + CVE-2026-109719: Race condition, use-after-free in the Graphics: CanvasWebGL component
  + CVE-2026-109720: JIT miscompilation in the JavaScript: WebAssembly component
  + CVE-2026-109721: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-109722: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-109723: Integer overflow in the Layout: Text and Fonts component
  + CVE-2026-109724: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-109725: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-109726: Use-after-free in the SVG component
  + CVE-2026-109727: Use-after-free in the Audio/Video component
  + CVE-2026-109728: Use-after-free in the DOM: Animation component
  + CVE-2026-109729: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-109730: Integer overflow in the Graphics component
  + CVE-2026-109731: Incorrect boundary conditions in the Graphics: Canvas2D component
  + CVE-2026-109732: Use-after-free in the DOM: Streams component
  + CVE-2026-109733: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-109734: Mitigation bypass in the DOM: Security component
  + CVE-2026-109735: Use-after-free in the DOM: Animation component
  + CVE-2026-109736: Frame poisoning in the Layout component
  + CVE-2026-109737: Mitigation bypass in the Enterprise Policies component
  + CVE-2026-109738: Use-after-free in the Audio/Video: Playback component
  + CVE-2026-109739: Privilege escalation in the WebExtensions component
  + CVE-2026-109740: Sandbox escape due to incorrect boundary conditions in the Widget: Win32 component
  + CVE-2026-109741: Use-after-free in the Storage: Bucket File System component
  + CVE-2026-109742: Information disclosure in the PDF Viewer component
  + CVE-2026-109743: Privilege escalation in the Panning and Zooming component
  + CVE-2026-109744: Other issue in the DOM: File component
  + CVE-2026-109745: Sandbox escape due to uninitialized memory in the DOM: Web Serial component
  + CVE-2026-109746: Mitigation bypass in the DOM: Security component
  + CVE-2026-109747: Other issue in the Address Bar component
  + CVE-2026-109748: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-109749: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-109750: Site isolation issue in the DOM: Web Authentication component
  + CVE-2026-109751: Information disclosure in the Networking component
  + CVE-2026-109752: Use-after-free in the DOM: Workers component
  + CVE-2026-109753: Incorrect boundary conditions in the Layout component
  + CVE-2026-109754: Incorrect boundary conditions in the DOM: Editor component
  + CVE-2026-109755: Sandbox escape in the DOM: Content Processes component
  + CVE-2026-109756: Privilege escalation in the DOM: Navigation component
  + CVE-2026-109757: Sandbox escape due to race condition in the Networking component
  + CVE-2026-109759: Site isolation issue in the Networking component
  + CVE-2026-109760: Mitigation bypass in the Networking: HTTP component
  + CVE-2026-109761: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-109762: Incorrect boundary conditions in the SVG component
  + CVE-2026-109763: Mitigation bypass in the File Handling component
  + CVE-2026-109764: Mitigation bypass in the Enterprise Policies component
  + CVE-2026-109765: Race condition, use-after-free in the Graphics: Text component
  + CVE-2026-109766: Mitigation bypass in the Enterprise Policies component
  + CVE-2026-109767: Information disclosure in the Networking component
  + CVE-2026-109768: Denial-of-service in the Site Reports component
  + CVE-2026-109769: Information disclosure in the Networking: Cache component
  + CVE-2026-109770: Spoofing issue in the DOM: Web Serial component
  + CVE-2026-109771: Information disclosure in the WebRTC: Networking component
  + CVE-2026-109772: Same-origin policy bypass in the DevTools component
  + CVE-2026-109773: Denial-of-service in the Sync component
  + CVE-2026-109774: Invalid pointer, undefined behavior in the DOM: Notifications component
  + CVE-2026-109775: Denial-of-service in the WebRTC component
  + CVE-2026-109776: Race condition in the XPCOM component
  + CVE-2026-109777: Information disclosure in the Storage: IndexedDB component
  + CVE-2026-109778: Privilege escalation in the WebExtensions component
  + CVE-2026-109779: Race condition in the Networking: DNS component
  + CVE-2026-109780: Mitigation bypass in the DOM: Core & HTML component
  + CVE-2026-109781: Denial-of-service in the Printing: Output component

* Wed Oct 07 2026 Ajrat Makhmutov <rauty@altlinux.org> 157.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-106016: Mitigation bypass in the File Handling component

* Tue Sep 29 2026 Ajrat Makhmutov <rauty@altlinux.org> 157.0-alt1
- New version.
- Fixes:
  + CVE-2026-100756: Incorrect boundary conditions in the Audio/Video: Playback component
  + CVE-2026-100757: Use-after-free in the Widget component
  + CVE-2026-100758: Sandbox escape in the DOM: Navigation component
  + CVE-2026-100759: Uninitialized memory in the Storage: Quota Manager component
  + CVE-2026-100760: Sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-100761: Privilege escalation due to use-after-free in the Graphics: WebGPU component
  + CVE-2026-100762: Sandbox escape due to use-after-free in the DOM: Content Processes component
  + CVE-2026-100763: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-100764: Privilege escalation due to incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-100765: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-100766: Information disclosure in the Networking: JAR component
  + CVE-2026-100767: Use-after-free in the Networking: Cache component
  + CVE-2026-100768: Use-after-free in the Graphics: WebGPU component
  + CVE-2026-100769: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-100770: Sandbox escape due to use-after-free in the DOM: Content Processes component
  + CVE-2026-100771: Undefined behavior in the DOM: Streams component
  + CVE-2026-100772: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-100773: Use-after-free in the Storage: IndexedDB component
  + CVE-2026-100774: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-100775: Sandbox escape in the Graphics component
  + CVE-2026-100776: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-100777: Use-after-free in the Graphics: Canvas2D component
  + CVE-2026-100778: Sandbox escape due to use-after-free in the DOM: Core & HTML component
  + CVE-2026-100779: Use-after-free in the XSLT component
  + CVE-2026-100780: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-100781: Sandbox escape due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-100782: Privilege escalation due to incorrect boundary conditions in the Graphics component
  + CVE-2026-100783: Uninitialized memory in the Audio/Video component
  + CVE-2026-100784: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-100785: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-100786: Sandbox escape due to use-after-free in the Graphics component
  + CVE-2026-100787: Sandbox escape in the XUL component
  + CVE-2026-100788: Invalid pointer in the JavaScript: WebAssembly component
  + CVE-2026-100789: Use-after-free in the Graphics: Canvas2D component
  + CVE-2026-100790: Use-after-free in the XSLT component
  + CVE-2026-100791: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-100792: JIT miscompilation in the JavaScript: WebAssembly component
  + CVE-2026-100793: JIT miscompilation in the JavaScript Engine component
  + CVE-2026-100794: Sandbox escape due to incorrect boundary conditions in the Internationalization component
  + CVE-2026-96869: Information disclosure in the Networking component
  + CVE-2026-100795: Denial-of-service in the Networking component
  + CVE-2026-100796: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-100797: Privilege escalation due to use-after-free in the Graphics: WebRender component
  + CVE-2026-100798: Cryptography misuse in Storage: Quota Manager component
  + CVE-2026-100799: Uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-100800: Sandbox escape due to use-after-free in the Disability Access APIs component
  + CVE-2026-100801: Privilege escalation in the DLL Services component
  + CVE-2026-100802: Uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-100803: Same-origin policy bypass in the WebExtensions component
  + CVE-2026-100804: Sandbox escape due to use-after-free in the Preferences: Backend component
  + CVE-2026-100805: Race condition, use-after-free in the Audio/Video component
  + CVE-2026-100806: Uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-100807: Privilege escalation in the DOM: Service Workers component
  + CVE-2026-100808: Mitigation bypass in the DOM: Service Workers component
  + CVE-2026-100809: Same-origin policy bypass in the DevTools component
  + CVE-2026-100810: Other issue in the DevTools component
  + CVE-2026-100811: Sandbox escape due to use-after-free in the DOM: Core & HTML component
  + CVE-2026-100812: Denial-of-service in the Graphics component
  + CVE-2026-100813: Invalid pointer in the JavaScript Engine: JIT component
  + CVE-2026-100814: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-100815: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-100816: Site isolation issue in the DOM: Networking component
  + CVE-2026-100817: Other issue in the JavaScript: WebAssembly component
  + CVE-2026-100818: Sandbox escape due to use-after-free in the Widget: Gtk component
  + CVE-2026-100819: Sandbox escape due to incorrect boundary conditions in the XPCOM component
  + CVE-2026-100820: Privilege escalation in the Address Bar component
  + CVE-2026-100821: Site isolation issue in the Panning and Zooming component
  + CVE-2026-100822: Spoofing issue in the Networking: HTTP component
  + CVE-2026-100823: Spoofing issue in the Downloads component in Firefox for Android
  + CVE-2026-100824: Privilege escalation in the Places component
  + CVE-2026-100825: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-100826: Denial-of-service in the Storage: StorageManager component
  + CVE-2026-100828: Mitigation bypass in the Bookmarks & History component
  + CVE-2026-100829: Mitigation bypass in the DOM: Security component
  + CVE-2026-100830: Mitigation bypass in the DOM: Navigation component
  + CVE-2026-100831: Use-after-free in the DOM: UI Events & Focus Handling component

* Wed Sep 23 2026 Ajrat Makhmutov <rauty@altlinux.org> 156.0.1-alt1
- New version.

* Tue Sep 15 2026 Ajrat Makhmutov <rauty@altlinux.org> 156.0-alt1
- New version.
- Fixes:
  + CVE-2026-92033: Privilege escalation in Firefox for Android
  + CVE-2026-92005: Use-after-free in the Audio/Video: Web Codecs component
  + CVE-2026-92006: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92007: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92008: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92009: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92010: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92011: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92012: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92013: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-92015: Privilege escalation in the WebExtensions component
  + CVE-2026-92034: Site isolation issue in the Graphics component
  + CVE-2026-92035: Sandbox escape due to incorrect boundary conditions in the Graphics component
  + CVE-2026-92016: Use-after-free in the Disability Access APIs component
  + CVE-2026-92017: Privilege escalation in the DOM: Service Workers component
  + CVE-2026-92018: Sandbox escape in the DOM: Core & HTML component
  + CVE-2026-92019: Mitigation bypass in the Remote Settings Client component
  + CVE-2026-92020: Privilege escalation due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-92022: Use-after-free in the DOM: HTML Parser component
  + CVE-2026-92023: Use-after-free in the XML component
  + CVE-2026-92024: Use-after-free in the SVG component
  + CVE-2026-92025: Use-after-free in the DOM: Navigation component
  + CVE-2026-92026: Use-after-free in the Networking component
  + CVE-2026-92036: Incorrect boundary conditions in the Networking: HTTP component
  + CVE-2026-92027: Use-after-free in the DOM: Streams component
  + CVE-2026-92028: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-92029: Use-after-free in the SVG component
  + CVE-2026-92037: Incorrect boundary conditions in the DOM: Animation component
  + CVE-2026-92038: Mitigation bypass in the Remote Settings Client component
  + CVE-2026-92039: Mitigation bypass in the DOM: Notifications component
  + CVE-2026-92040: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-92041: Mitigation bypass in the DOM: Networking component
  + CVE-2026-92042: Race condition in the DOM: Content Processes component
  + CVE-2026-92043: Privilege escalation due to incorrect boundary conditions in the Audio/Video component
  + CVE-2026-92044: Information disclosure in the Networking: HTTP component
  + CVE-2026-92045: Sandbox escape due to incorrect boundary conditions in the WebRTC component
  + CVE-2026-92030: Mitigation bypass in the DOM: Copy & Paste and Drag & Drop component
  + CVE-2026-92046: Use-after-free in the Graphics component
  + CVE-2026-92047: Privilege escalation in the Crash Reporting component
  + CVE-2026-92048: Sandbox escape due to incorrect boundary conditions in the Widget: Win32 component
  + CVE-2026-92049: Use-after-free in the Widget: Win32 component
  + CVE-2026-92050: Sandbox escape due to race condition in the XPConnect component
  + CVE-2026-92051: Spoofing issue due to invalid pointer in the Graphics component
  + CVE-2026-92052: Privilege escalation due to uninitialized memory in the Graphics: CanvasWebGL component
  + CVE-2026-92053: Privilege escalation in the Graphics: CanvasWebGL component
  + CVE-2026-92054: Privilege escalation in the Memory component
  + CVE-2026-92055: Privilege escalation in the DevTools component
  + CVE-2026-92056: Use-after-free in the Graphics: Text component
  + CVE-2026-92057: Mitigation bypass in the Enterprise Policies component
  + CVE-2026-92031: Information disclosure in the Graphics: ImageLib component
  + CVE-2026-92032: Sandbox escape due to invalid pointer in the Graphics component
  + CVE-2026-92058: Use-after-free in the Graphics component
  + CVE-2026-92059: Incorrect boundary conditions in the DOM: Editor component
  + CVE-2026-92060: Use-after-free in the Internationalization component
  + CVE-2026-92061: Incorrect boundary conditions in the Security: Process Sandboxing component
  + CVE-2026-92062: Privilege escalation in the Session Restore component
  + CVE-2026-92063: Denial-of-service in the Audio/Video component
  + CVE-2026-92064: Sandbox escape due to incorrect boundary conditions in the Widget: Win32 component
  + CVE-2026-92065: Sandbox escape due to incorrect boundary conditions in the Widget: Win32 component
  + CVE-2026-92066: Sandbox escape in the Profile Backup component
  + CVE-2026-92067: Use-after-free in the Widget: Gtk component
  + CVE-2026-92068: Site isolation issue in the Reader Mode component
  + CVE-2026-92069: Spoofing issue in the DOM: Navigation component
  + CVE-2026-92070: Information disclosure in the Networking component
  + CVE-2026-92071: Sandbox escape due to incorrect boundary conditions in the Widget: Win32 component
  + CVE-2026-92072: Incorrect boundary conditions in the Safe Browsing component
  + CVE-2026-92073: Privilege escalation in the Enterprise Policies component
  + CVE-2026-92074: Mitigation bypass in the Popup Blocker component
  + CVE-2026-92075: Mitigation bypass in the Networking component
  + CVE-2026-92076: Incorrect boundary conditions in the Networking component
  + CVE-2026-92077: Denial-of-service in the SVG component
  + CVE-2026-92078: Denial-of-service in the Security component
  + CVE-2026-92079: Mitigation bypass in the Widget: Win32 component

* Fri Sep 04 2026 Ajrat Makhmutov <rauty@altlinux.org> 155.0.1-alt1
- New version.

* Tue Sep 01 2026 Ajrat Makhmutov <rauty@altlinux.org> 155.0-alt1
- New version.
- Fixes:
  + CVE-2026-84117: Privilege escalation in Firefox for Android
  + CVE-2026-84118: Use-after-free in the JavaScript: GC component
  + CVE-2026-84119: Sandbox escape due to use-after-free in the DOM: Navigation component
  + CVE-2026-84120: Use-after-free in the Audio/Video component
  + CVE-2026-84121: Sandbox escape due to use-after-free in the DOM: Security component
  + CVE-2026-84122: Use-after-free in the Audio/Video component
  + CVE-2026-84123: Privilege escalation due to use-after-free in the Graphics: WebGPU component
  + CVE-2026-84124: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-84125: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-84126: Incorrect boundary conditions in the Layout: Grid component
  + CVE-2026-84127: Information disclosure in the WebExtensions component in Firefox for Android
  + CVE-2026-84128: Privilege escalation in the WebDriver BiDi component
  + CVE-2026-84129: Site isolation issue in the DOM: Navigation component
  + CVE-2026-84130: Information disclosure in the Graphics: WebGPU component
  + CVE-2026-84131: Privilege escalation due to invalid pointer in the Graphics component
  + CVE-2026-84132: Information disclosure in the Networking: HTTP component
  + CVE-2026-84133: Site isolation issue in the DOM: Push Subscriptions component
  + CVE-2026-84134: Other issue in the Profile Backup component
  + CVE-2026-84135: Other issue in Firefox Focus for Android
  + CVE-2026-84136: Other issue in the DOM: Navigation component
  + CVE-2026-84137: Spoofing issue in the DOM: Core & HTML component
  + CVE-2026-84138: Denial-of-service in the PDF Viewer component
  + CVE-2026-84139: Clickjacking issue in the DOM: Events component
  + CVE-2026-84140: Site isolation issue in the DOM: Navigation component
  + CVE-2026-84141: Integer overflow in the Graphics: ImageLib component
  + CVE-2026-84142: Internally found bugs fixed in Firefox 155
  + CVE-2026-84143: Internally found bugs fixed in Firefox 155, Firefox ESR 153.2 and Firefox ESR 140.15
  + CVE-2026-84144: Internally found bugs fixed in Firefox 155 and Firefox ESR 153.2
  + CVE-2026-84145: Internally found bugs fixed in Firefox 155, Firefox ESR 153.2, Firefox ESR 140.15 and Firefox ESR 115.40

* Thu Aug 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 154.0.1-alt1
- New version.
- Fix FTBFS with rustc 1.98: new *-oe-linux-* targets made
  rust target detection ambiguous (mozilla bug 2053518).

* Tue Aug 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 154.0-alt1
- New version.
- Fixes:
  + CVE-2026-75874: Sandbox escape in the Remote Settings Client component
  + CVE-2026-74934: Site isolation issue in the Graphics: CanvasWebGL component
  + CVE-2026-74935: Privilege escalation in the DOM: Networking component
  + CVE-2026-74936: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-74937: Use-after-free in the JavaScript: GC component
  + CVE-2026-74938: Mitigation bypass in the JavaScript: GC component
  + CVE-2026-74939: Privilege escalation in the DOM: Navigation component
  + CVE-2026-74940: Use-after-free in the Graphics: Text component
  + CVE-2026-74941: Privilege escalation in the Graphics: CanvasWebGL component
  + CVE-2026-74942: Privilege escalation in the Remote Settings Client component
  + CVE-2026-74943: Use-after-free in the Graphics: ImageLib component
  + CVE-2026-74944: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-74945: Information disclosure in the Graphics: Text component
  + CVE-2026-74946: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-74947: Privilege escalation due to invalid pointer in the Graphics component
  + CVE-2026-74948: Information disclosure in the Graphics component
  + CVE-2026-74949: Privilege escalation due to use-after-free in the Graphics: Canvas2D component
  + CVE-2026-74950: Privilege escalation in the Downloads API component
  + CVE-2026-74951: Clickjacking issue in Firefox for Android
  + CVE-2026-74952: Privilege escalation in the Application Update component
  + CVE-2026-74953: Privilege escalation in the Networking: Cookies component
  + CVE-2026-74954: Information disclosure due to side-channel in the Storage: Cache API component
  + CVE-2026-74955: Privilege escalation in the Request Handling component
  + CVE-2026-74956: Same-origin policy bypass in the DOM: Service Workers component
  + CVE-2026-74957: Mitigation bypass in the Safe Browsing component
  + CVE-2026-74958: Information disclosure in the WebRTC component
  + CVE-2026-74959: Mitigation bypass in the Storage: Cache API component
  + CVE-2026-74960: Site isolation issue in the WebExtensions component
  + CVE-2026-74961: Side-channel in the Web Audio component
  + CVE-2026-74962: Site isolation issue in the Networking: Cookies component
  + CVE-2026-74963: Same-origin policy bypass in the Networking: Cookies component
  + CVE-2026-74964: Integer overflow in the Graphics component
  + CVE-2026-74965: Privilege escalation in the Shell Integration component
  + CVE-2026-74966: Information disclosure in the Form Autofill component
  + CVE-2026-74967: Same-origin policy bypass in the Audio/Video: Playback component
  + CVE-2026-74968: Site isolation issue in the Graphics: WebRender component
  + CVE-2026-74969: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-74970: Site isolation issue in the Graphics component
  + CVE-2026-74971: Information disclosure in the DOM: UI Events & Focus Handling component
  + CVE-2026-74972: Information disclosure in the DOM: Push Subscriptions component
  + CVE-2026-74973: Race condition, use-after-free in the Graphics component
  + CVE-2026-74974: Same-origin policy bypass in the Graphics: ImageLib component
  + CVE-2026-74975: Spoofing issue in the Downloads component in Firefox for Android
  + CVE-2026-74976: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-74977: Integer overflow in the Graphics component
  + CVE-2026-74978: Clickjacking issue in the Widget component
  + CVE-2026-74979: Mitigation bypass in the Add-ons Manager component
  + CVE-2026-74980: Clickjacking issue in the Downloads component in Firefox for Android
  + CVE-2026-74981: Site isolation issue in the Audio/Video: Web Codecs component
  + CVE-2026-74982: Denial-of-service in the Widget component
  + CVE-2026-74983: Mitigation bypass in the Data Loss Prevention component
  + CVE-2026-74984: Race condition in the JavaScript Engine component
  + CVE-2026-74985: Privilege escalation in the Enterprise Policies component
  + CVE-2026-74986: Site isolation issue in the CSS Parsing and Computation component
  + CVE-2026-74987: Internally found bugs fixed in Firefox ESR 140.14, Firefox ESR 153.1 and Firefox 154
  + CVE-2026-74988: Internally found bugs fixed in Firefox ESR 153.1 and Firefox 154
  + CVE-2026-74989: Internally found bugs fixed in Firefox 154
  + CVE-2026-74990: Internally found bugs fixed in Firefox ESR 115.39, Firefox ESR 140.14, Firefox ESR 153.1 and Firefox 154

* Tue Aug 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0.4-alt1
- New version.

* Tue Aug 04 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0.3-alt1
- New version.

* Thu Jul 30 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0.1-alt1
- New version.

* Wed Jul 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0-alt1
- New version.
- Build with llvm21.1 (upstream requires clang >= 19.0).
- Raise minimal rust/cargo version to 1.90.0.
- Fixes:
  + CVE-2026-16349: Same-origin policy bypass in the DOM: Navigation component
  + CVE-2026-16350: Incorrect boundary conditions in the Audio/Video: cubeb component
  + CVE-2026-16362: Use-after-free in the WebRTC: Audio/Video component
  + CVE-2026-16351: Sandbox escape due to use-after-free in the DOM: Navigation component
  + CVE-2026-16352: Sandbox escape due to use-after-free in the Disability Access APIs component
  + CVE-2026-16363: JIT miscompilation in the JavaScript: WebAssembly component
  + CVE-2026-16364: Incorrect boundary conditions in the Audio/Video: Playback component
  + CVE-2026-16365: Privilege escalation in the DOM: Workers component
  + CVE-2026-16366: Privilege escalation in the DOM: Navigation component
  + CVE-2026-16353: Invalid pointer in the DOM: Bindings (WebIDL) component
  + CVE-2026-16354: Information disclosure in the Graphics: ImageLib component
  + CVE-2026-16367: Sandbox escape due to invalid pointer in the Disability Access APIs component
  + CVE-2026-16368: Incorrect boundary conditions in the JavaScript: WebAssembly component
  + CVE-2026-16369: Integer overflow in the JavaScript: WebAssembly component
  + CVE-2026-16355: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-16356: Sandbox escape due to use-after-free in the Disability Access APIs component
  + CVE-2026-16357: Incorrect boundary conditions in the Graphics component
  + CVE-2026-16370: Mitigation bypass in the DOM: Networking component
  + CVE-2026-16371: Privilege escalation in the DOM: Navigation component
  + CVE-2026-16372: Privilege escalation in the DOM: Content Processes component
  + CVE-2026-16373: Information disclosure in the Privacy component in Firefox for Android
  + CVE-2026-16374: Information disclosure in the Framework component in DevTools
  + CVE-2026-16375: Site isolation issue in the Networking: HTTP component
  + CVE-2026-16376: Denial-of-service in the Graphics: WebGPU component
  + CVE-2026-16377: Mitigation bypass in the PDF Viewer component
  + CVE-2026-16378: Other issue in the DOM: Copy &amp; Paste and Drag &amp; Drop component
  + CVE-2026-16379: Privilege escalation in the DOM: Content Processes component
  + CVE-2026-16358: Site isolation issue in the Graphics: WebRender component
  + CVE-2026-16380: Mitigation bypass in the Networking component
  + CVE-2026-16381: Same-origin policy bypass in the Networking: DNS component
  + CVE-2026-16382: Mitigation bypass in the DOM: Service Workers component
  + CVE-2026-16383: Mitigation bypass in the DOM: Networking component
  + CVE-2026-16384: Information disclosure due to uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-16385: Information disclosure due to uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-16386: Information disclosure due to uninitialized memory in the Graphics: WebGPU component
  + CVE-2026-16387: Site isolation issue in the Networking component
  + CVE-2026-16388: Sandbox escape in the DOM: Networking component
  + CVE-2026-16389: Incorrect boundary conditions, integer overflow in the Libraries component in NSS
  + CVE-2026-16390: Mitigation bypass in the Enterprise Policies component
  + CVE-2026-16391: Information disclosure in the Storage: IndexedDB component
  + CVE-2026-16392: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-16393: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-16359: Incorrect boundary conditions in the Audio/Video: GMP component
  + CVE-2026-16394: Mitigation bypass in the DOM: Security component
  + CVE-2026-16395: Integer overflow in the Audio/Video component
  + CVE-2026-16396: Privilege escalation in WebExtensions
  + CVE-2026-16397: Clickjacking issue in the WebExtensions component in Firefox for Android
  + CVE-2026-16398: Site isolation issue in the Graphics component
  + CVE-2026-16399: Site isolation issue in the DOM: Navigation component
  + CVE-2026-16400: Information disclosure in the DOM: Security component
  + CVE-2026-16401: Privilege escalation in the Data Loss Prevention component
  + CVE-2026-16402: Integer overflow in the Graphics: ImageLib component
  + CVE-2026-16403: Spoofing issue in the Address Bar component
  + CVE-2026-16404: Spoofing issue in Firefox for Android
  + CVE-2026-16405: Information disclosure in the Networking: WebSockets component
  + CVE-2026-16406: Mitigation bypass in the Networking component
  + CVE-2026-16407: Mitigation bypass in the DOM: Service Workers component
  + CVE-2026-16408: Integer overflow in the Audio/Video: Playback component
  + CVE-2026-16409: Invalid pointer in the Security: PSM component
  + CVE-2026-16410: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-16411: Memory safety bugs fixed in Firefox 153
  + CVE-2026-16412: Memory safety bugs fixed in Firefox ESR 140.13 and Firefox 153
  + CVE-2026-16360: Memory safety bugs fixed in Firefox ESR 115.38, Firefox ESR 140.13 and Firefox 153

* Tue Jul 14 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.6-alt1
- New version.
- Fixes:
  + CVE-2026-15718: Invalid pointer in the JavaScript: WebAssembly component
  + CVE-2026-15719: Site isolation in the DOM: Navigation component

* Wed Jul 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.5-alt1
- New version.

* Tue Jun 30 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.4-alt1
- New version.
- Fixes:
  + CVE-2026-14241: Memory safety bugs fixed in Firefox 152.0.4

* Fri Jun 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.3-alt1
- New version.

* Wed Jun 24 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.2-alt1
- New version.

* Fri Jun 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.1-alt1
- New version.

* Wed Jun 17 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0-alt1
- New version.
- Fixes:
  + CVE-2026-12289: Privilege escalation in the Graphics: WebRender component
  + CVE-2026-12290: Memory safety bug fixed in Firefox 152
  + CVE-2026-12291: Use-after-free in the Networking: HTTP component
  + CVE-2026-12292: Incorrect boundary conditions in the Web Audio component
  + CVE-2026-12293: Use-after-free in the Graphics: WebGPU component
  + CVE-2026-12294: Sandbox escape in the DOM: Workers component
  + CVE-2026-12295: Sandbox escape in the DOM: Navigation component
  + CVE-2026-12296: Sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-12297: Sandbox escape due to incorrect boundary conditions in the Networking component
  + CVE-2026-12298: Memory safety bug fixed in Firefox 152
  + CVE-2026-12299: JIT miscompilation in the DOM: Core & HTML component
  + CVE-2026-12300: Memory safety bug fixed in Firefox 152
  + CVE-2026-12301: Memory safety bug fixed in Firefox 152
  + CVE-2026-12302: Mitigation bypass in the DOM: Security component
  + CVE-2026-12303: Information disclosure due to incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-12304: Same-origin policy bypass in the Networking: Cookies component
  + CVE-2026-12305: Memory safety bug fixed in Firefox 152
  + CVE-2026-12306: Memory safety bug fixed in Firefox 152
  + CVE-2026-12307: Memory safety bug fixed in Firefox 152
  + CVE-2026-12308: Memory safety bug fixed in Firefox 152
  + CVE-2026-12309: Memory safety bug fixed in Firefox 152
  + CVE-2026-12310: Memory safety bug fixed in Firefox 152
  + CVE-2026-12311: Information disclosure, sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-12312: Memory safety bug fixed in Firefox 152
  + CVE-2026-12313: Information disclosure, sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-12314: Memory safety bug fixed in Firefox 152
  + CVE-2026-12315: Mitigation bypass in the DOM: Security component
  + CVE-2026-12316: Mitigation bypass in the DOM: Security component
  + CVE-2026-12317: Memory safety bug fixed in Firefox 152
  + CVE-2026-12318: Incorrect boundary conditions in the Libraries component in NSS
  + CVE-2026-12319: Denial-of-service in the Audio/Video: Playback component
  + CVE-2026-12320: Information disclosure in the Password Manager component
  + CVE-2026-12321: JIT miscompilation in the JavaScript: WebAssembly component
  + CVE-2026-12322: Clickjacking issue in the Widget: Gtk component
  + CVE-2026-12323: Spoofing issue in the DOM: Core & HTML component
  + CVE-2026-12324: Incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-12325: Denial-of-service in the Graphics: ImageLib component
  + CVE-2026-12326: Memory safety bugs fixed in Firefox 152 and Thunderbird 152
  + CVE-2026-12327: Memory safety bugs fixed in Firefox ESR 140.12, Thunderbird ESR 140.12, Firefox 152 and Thunderbird 152
  + CVE-2026-12328: Memory safety bugs fixed in Firefox ESR 115.37, Firefox ESR 140.12, Thunderbird ESR 140.12, Firefox 152 and Thunderbird 152

* Thu Jun 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0.4-alt1
- New version.
- Backport upstream glslopt 0.1.13 to fix the build with glibc 2.43,
  whose <stdlib.h> now provides once_flag/call_once.

* Wed Jun 03 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0.3-alt1
- New version.
- Fixes:
  + CVE-2026-10701: Incorrect boundary conditions in the Graphics: Text component
  + CVE-2026-10702: JIT miscompilation in the JavaScript Engine: JIT component

* Tue May 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0.2-alt1
- New version.

* Thu May 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0.1-alt1
- New version.

* Thu May 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0-alt2
- Add support for KDE system proxy settings (Closes: 51648).
- Fix User-Agent format in privacy preferences (Closes: 57449).
- Switch to a single cumulative patch generated by gear.
- Build the source tarball from an upstream git tag.
- Update package summary to current upstream wording.

* Wed May 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0-alt1
- New version.
- Fixes:
  + CVE-2026-8945: Sandbox escape in Firefox and Firefox Focus for Android
  + CVE-2026-8946: Incorrect boundary conditions in the Audio/Video: Web Codecs component
  + CVE-2026-8947: Use-after-free in the DOM: Bindings (WebIDL) component
  + CVE-2026-8948: Same-origin policy bypass in the DOM: Networking component
  + CVE-2026-8949: Integer overflow in the Widget: Win32 component
  + CVE-2026-8950: Same-origin policy bypass in the Networking: HTTP component
  + CVE-2026-8951: Spoofing issue in the Toolbar component in Firefox for Android
  + CVE-2026-8952: Privilege escalation in the Application Update component
  + CVE-2026-8953: Sandbox escape due to use-after-free in the Disability Access APIs component
  + CVE-2026-8954: Incorrect boundary conditions, integer overflow in the Audio/Video component
  + CVE-2026-8955: Privilege escalation in the DOM: Workers component
  + CVE-2026-8956: Integer overflow in the Networking: JAR component
  + CVE-2026-8957: Privilege escalation in the Enterprise Policies component
  + CVE-2026-8958: Information disclosure, sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-8959: Sandbox escape due to incorrect boundary conditions in the Widget: Win32 component
  + CVE-2026-8960: Spoofing issue in WebExtensions
  + CVE-2026-8961: Spoofing issue in the Form Autofill component
  + CVE-2026-8962: Mitigation bypass in the DOM: Security component
  + CVE-2026-8963: Spoofing issue in the Web Speech component
  + CVE-2026-8964: Spoofing issue in the Popup Blocker component
  + CVE-2026-8965: Information disclosure in the DOM: Security component
  + CVE-2026-8966: Information disclosure in the IP Protection component
  + CVE-2026-8967: Information disclosure in the Graphics: WebGPU component
  + CVE-2026-8968: Denial-of-service due to invalid pointer in the Audio/Video: Web Codecs component
  + CVE-2026-8969: Mitigation bypass in the DOM: Security component
  + CVE-2026-8970: Privilege escalation in the Security component
  + CVE-2026-8971: Same-origin policy bypass in the Networking: JAR component
  + CVE-2026-8972: Privilege escalation in the WebRTC: Audio/Video component
  + CVE-2026-8973: Memory safety bugs fixed in Firefox 151
  + CVE-2026-8974: Memory safety bugs fixed in Firefox ESR 140.11 and Firefox 151
  + CVE-2026-8975: Memory safety bugs fixed in Firefox ESR 115.36, Firefox ESR 140.11 and Firefox 151

* Thu May 14 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0.3-alt1
- New version.
- Fixes:
  + CVE-2026-8388: Incorrect boundary conditions in the JavaScript Engine: JIT component
  + CVE-2026-8389: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-8390: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-8391: Other issue in the JavaScript Engine component
  + CVE-2026-8401: Sandbox escape in the Profile Backup component

* Fri May 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0.2-alt1
- New version.
- Fixes:
  + CVE-2026-8090: Use-after-free in the DOM: Networking component
  + CVE-2026-8092: Memory safety bugs fixed in Firefox ESR 115.35.2, Firefox ESR 140.10.2 and Firefox 150.0.2
  + CVE-2026-8093: Memory safety bugs fixed in Firefox 150.0.2

* Wed Apr 29 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-7320: Information disclosure due to incorrect boundary conditions in the Audio/Video component
  + CVE-2026-7322: Memory safety bugs fixed in Firefox ESR 115.35.1, Firefox ESR 140.10.1 and Firefox 150.0.1
  + CVE-2026-7323: Memory safety bugs fixed in Firefox ESR 140.10.1 and Firefox 150.0.1
  + CVE-2026-7324: Memory safety bugs fixed in Firefox 150.0.1

* Wed Apr 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0-alt1
- New version.
- Fixes:
  + CVE-2026-6746: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-6747: Use-after-free in the WebRTC component
  + CVE-2026-6748: Uninitialized memory in the Audio/Video: Web Codecs component
  + CVE-2026-6749: Information disclosure due to uninitialized memory in the Graphics: Canvas2D component
  + CVE-2026-6750: Privilege escalation in the Graphics: WebRender component
  + CVE-2026-6751: Uninitialized memory in the Audio/Video: Web Codecs component
  + CVE-2026-6752: Incorrect boundary conditions in the WebRTC component
  + CVE-2026-6753: Incorrect boundary conditions in the WebRTC component
  + CVE-2026-6754: Use-after-free in the JavaScript Engine component
  + CVE-2026-6755: Mitigation bypass in the DOM: postMessage component
  + CVE-2026-6756: Mitigation bypass in Firefox for Android
  + CVE-2026-6757: Invalid pointer in the JavaScript: WebAssembly component
  + CVE-2026-6758: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-6759: Use-after-free in the Widget: Cocoa component
  + CVE-2026-6760: Mitigation bypass in the Networking: Cookies component
  + CVE-2026-6761: Privilege escalation in the Networking component
  + CVE-2026-6762: Spoofing issue in the DOM: Core & HTML component
  + CVE-2026-6763: Mitigation bypass in the File Handling component
  + CVE-2026-6764: Incorrect boundary conditions in the DOM: Device Interfaces component
  + CVE-2026-6765: Information disclosure in the Form Autofill component
  + CVE-2026-6766: Incorrect boundary conditions in the Libraries component in NSS
  + CVE-2026-6767: Other issue in the Libraries component in NSS
  + CVE-2026-6768: Mitigation bypass in the Networking: Cookies component
  + CVE-2026-6769: Privilege escalation in the Debugger component
  + CVE-2026-6770: Other issue in the Storage: IndexedDB component
  + CVE-2026-6771: Mitigation bypass in the DOM: Security component
  + CVE-2026-6772: Incorrect boundary conditions in the Libraries component in NSS
  + CVE-2026-6773: Denial-of-service due to integer overflow in the Graphics: WebGPU component
  + CVE-2026-6774: Mitigation bypass in the DOM: Security component
  + CVE-2026-6775: Incorrect boundary conditions in the WebRTC component
  + CVE-2026-6776: Incorrect boundary conditions in the WebRTC: Networking component
  + CVE-2026-6777: Other issue in the Networking: DNS component
  + CVE-2026-6778: Invalid pointer in the Audio/Video: Playback component
  + CVE-2026-6779: Other issue in the JavaScript Engine component
  + CVE-2026-6780: Denial-of-service in the Audio/Video: Playback component
  + CVE-2026-6781: Denial-of-service in the Audio/Video: Playback component
  + CVE-2026-6782: Information disclosure in the IP Protection component
  + CVE-2026-6783: Incorrect boundary conditions, integer overflow in the Audio/Video: Playback component
  + CVE-2026-6784: Memory safety bugs fixed in Firefox 150 and Thunderbird 150
  + CVE-2026-6785: Memory safety bugs fixed in Firefox ESR 115.35, Firefox ESR 140.10, Thunderbird ESR 140.10, Firefox 150 and Thunderbird 150
  + CVE-2026-6786: Memory safety bugs fixed in Firefox ESR 140.10, Thunderbird ESR 140.10, Firefox 150 and Thunderbird 150

* Wed Apr 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 149.0.2-alt1
- New version (149.0.2).
- Fixes:
  + CVE-2026-5732: Incorrect boundary conditions, integer overflow in the Graphics: Text component
  + CVE-2026-5733: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-5731: Memory safety bugs fixed in Firefox ESR 115.34.1, Firefox ESR 140.9.1, Thunderbird ESR 140.9.1, Firefox 149.0.2 and Thunderbird 149.0.2
  + CVE-2026-5734: Memory safety bugs fixed in Firefox ESR 140.9.1, Thunderbird ESR 140.9.1, Firefox 149.0.2 and Thunderbird 149.0.2
  + CVE-2026-5735: Memory safety bugs fixed in Firefox 149.0.2 and Thunderbird 149.0.2

* Thu Mar 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 149.0-alt1
- New version (149.0).
- Fixes:
  + CVE-2026-4684: Race condition, use-after-free in the Graphics: WebRender component
  + CVE-2026-4685: Incorrect boundary conditions in the Graphics: Canvas2D component
  + CVE-2026-4686: Incorrect boundary conditions in the Graphics: Canvas2D component
  + CVE-2026-4687: Sandbox escape due to incorrect boundary conditions in the Telemetry component
  + CVE-2026-4688: Sandbox escape due to use-after-free in the Disability Access APIs component
  + CVE-2026-4689: Sandbox escape due to incorrect boundary conditions, integer overflow in the XPCOM component
  + CVE-2026-4690: Sandbox escape due to incorrect boundary conditions, integer overflow in the XPCOM component
  + CVE-2026-4691: Use-after-free in the CSS Parsing and Computation component
  + CVE-2026-4692: Sandbox escape in the Responsive Design Mode component
  + CVE-2026-4693: Incorrect boundary conditions in the Audio/Video: Playback component
  + CVE-2026-4694: Incorrect boundary conditions, integer overflow in the Graphics component
  + CVE-2026-4695: Incorrect boundary conditions in the Audio/Video: Web Codecs component
  + CVE-2026-4696: Use-after-free in the Layout: Text and Fonts component
  + CVE-2026-4697: Incorrect boundary conditions in the Audio/Video: Web Codecs component
  + CVE-2026-4698: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-4699: Incorrect boundary conditions in the Layout: Text and Fonts component
  + CVE-2026-4700: Mitigation bypass in the Networking: HTTP component
  + CVE-2026-4701: Use-after-free in the JavaScript Engine component
  + CVE-2026-4722: Privilege escalation in the IPC component
  + CVE-2026-4702: JIT miscompilation in the JavaScript Engine component
  + CVE-2026-4723: Use-after-free in the JavaScript Engine component
  + CVE-2026-4724: Undefined behavior in the Audio/Video component
  + CVE-2026-4704: Denial-of-service in the WebRTC: Signaling component
  + CVE-2026-4705: Undefined behavior in the WebRTC: Signaling component
  + CVE-2026-4706: Incorrect boundary conditions in the Graphics: Canvas2D component
  + CVE-2026-4707: Incorrect boundary conditions in the Graphics: Canvas2D component
  + CVE-2026-4708: Incorrect boundary conditions in the Graphics component
  + CVE-2026-4709: Incorrect boundary conditions in the Audio/Video: GMP component
  + CVE-2026-4710: Incorrect boundary conditions in the Audio/Video component
  + CVE-2026-4711: Use-after-free in the Widget: Cocoa component
  + CVE-2026-4725: Sandbox escape due to use-after-free in the Graphics: Canvas2D component
  + CVE-2026-4712: Information disclosure in the Widget: Cocoa component
  + CVE-2026-4713: Incorrect boundary conditions in the Graphics component
  + CVE-2026-4714: Incorrect boundary conditions in the Audio/Video component
  + CVE-2026-4715: Uninitialized memory in the Graphics: Canvas2D component
  + CVE-2026-4716: Incorrect boundary conditions, uninitialized memory in the JavaScript Engine component
  + CVE-2026-4717: Privilege escalation in the Netmonitor component
  + CVE-2026-4726: Denial-of-service in the XML component
  + CVE-2025-59375: Denial-of-service in the XML component
  + CVE-2026-4727: Denial-of-service in the Libraries component in NSS
  + CVE-2026-4728: Spoofing issue in the Privacy: Anti-Tracking component
  + CVE-2026-4718: Undefined behavior in the WebRTC: Signaling component
  + CVE-2026-4719: Incorrect boundary conditions in the Graphics: Text component
  + CVE-2026-4720: Memory safety bugs fixed in Firefox ESR 140.9, Thunderbird ESR 140.9, Firefox 149 and Thunderbird 149
  + CVE-2026-4729: Memory safety bugs fixed in Firefox 149 and Thunderbird 149
  + CVE-2026-4721: Memory safety bugs fixed in Firefox ESR 115.34, Firefox ESR 140.9, Thunderbird ESR 140.9, Firefox 149 and Thunderbird 149

* Tue Mar 10 2026 Ajrat Makhmutov <rauty@altlinux.org> 148.0.2-alt1
- New version (148.0.2).
- Fixes:
  + CVE-2026-3845: Heap buffer overflow in the Audio/Video: Playback component in Firefox for Android
  + CVE-2026-3846: Same-origin policy bypass in the CSS Parsing and Computation component
  + CVE-2026-3847: Memory safety bugs fixed in Firefox 148.0.2

* Sat Feb 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 148.0-alt2
- Update l10n for the 148.

* Wed Feb 25 2026 Ajrat Makhmutov <rauty@altlinux.org> 148.0-alt1
- New version (148.0).
- Fixes:
  + CVE-2026-2757: Incorrect boundary conditions in the WebRTC: Audio/Video component
  + CVE-2026-2794: Information disclosure due to uninitialized memory in Firefox and Firefox Focus for Android
  + CVE-2026-2758: Use-after-free in the JavaScript: GC component
  + CVE-2026-2759: Incorrect boundary conditions in the Graphics: ImageLib component
  + CVE-2026-2795: Use-after-free in the JavaScript: GC component
  + CVE-2026-2760: Sandbox escape due to incorrect boundary conditions in the Graphics: WebRender component
  + CVE-2026-2761: Sandbox escape in the Graphics: WebRender component
  + CVE-2026-2762: Integer overflow in the JavaScript: Standard Library component
  + CVE-2026-2763: Use-after-free in the JavaScript Engine component
  + CVE-2026-2764: JIT miscompilation, use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-2796: JIT miscompilation in the JavaScript: WebAssembly component
  + CVE-2026-2797: Use-after-free in the JavaScript: GC component
  + CVE-2026-2765: Use-after-free in the JavaScript Engine component
  + CVE-2026-2766: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-2767: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-2768: Sandbox escape in the Storage: IndexedDB component
  + CVE-2026-2798: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-2769: Use-after-free in the Storage: IndexedDB component
  + CVE-2026-2799: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-2770: Use-after-free in the DOM: Bindings (WebIDL) component
  + CVE-2026-2771: Undefined behavior in the DOM: Core & HTML component
  + CVE-2026-2772: Use-after-free in the Audio/Video: Playback component
  + CVE-2026-2773: Incorrect boundary conditions in the Web Audio component
  + CVE-2026-2774: Integer overflow in the Audio/Video component
  + CVE-2026-2775: Mitigation bypass in the DOM: HTML Parser component
  + CVE-2026-2776: Sandbox escape due to incorrect boundary conditions in the Telemetry component in External Software
  + CVE-2026-2777: Privilege escalation in the Messaging System component
  + CVE-2026-2778: Sandbox escape due to incorrect boundary conditions in the DOM: Core & HTML component
  + CVE-2026-2779: Incorrect boundary conditions in the Networking: JAR component
  + CVE-2026-2800: Spoofing issue in the WebAuthn component in Firefox for Android
  + CVE-2026-2780: Privilege escalation in the Netmonitor component
  + CVE-2026-2781: Integer overflow in the Libraries component in NSS
  + CVE-2026-2801: Incorrect boundary conditions in the JavaScript: WebAssembly component
  + CVE-2026-2782: Privilege escalation in the Netmonitor component
  + CVE-2026-2783: Information disclosure due to JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-2802: Race condition in the JavaScript: GC component
  + CVE-2026-2803: Information disclosure, mitigation bypass in the Settings UI component
  + CVE-2026-2784: Mitigation bypass in the DOM: Security component
  + CVE-2026-2785: Invalid pointer in the JavaScript Engine component
  + CVE-2026-2804: Use-after-free in the JavaScript: WebAssembly component
  + CVE-2026-2786: Use-after-free in the JavaScript Engine component
  + CVE-2026-2805: Invalid pointer in the DOM: Core & HTML component
  + CVE-2026-2787: Use-after-free in the DOM: Window and Location component
  + CVE-2026-2788: Incorrect boundary conditions in the Audio/Video: GMP component
  + CVE-2026-2789: Use-after-free in the Graphics: ImageLib component
  + CVE-2026-2806: Uninitialized memory in the Graphics: Text component
  + CVE-2026-2790: Same-origin policy bypass in the Networking: JAR component
  + CVE-2026-2791: Mitigation bypass in the Networking: Cache component
  + CVE-2026-2807: Memory safety bugs fixed in Firefox 148 and Thunderbird 148
  + CVE-2026-2792: Memory safety bugs fixed in Firefox ESR 140.8, Thunderbird ESR 140.8, Firefox 148 and Thunderbird 148
  + CVE-2026-2793: Memory safety bugs fixed in Firefox ESR 115.33, Firefox ESR 140.8, Thunderbird ESR 140.8, Firefox 148 and Thunderbird 148

* Fri Feb 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0.4-alt1
- New version (147.0.4).
- Fixes:
  + CVE-2026-2447: Heap buffer overflow in libvpx

* Wed Jan 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0.2-alt1
- New version (147.0.2).
- Fixes:
  + CVE-2026-24868: Mitigation bypass in the Privacy: Anti-Tracking component
  + CVE-2026-24869: Use-after-free in the Layout: Scrolling and Overflow component

* Sat Jan 17 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0.1-alt1
- New version (147.0.1).

* Thu Jan 15 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0-alt1
- New version (147.0).
- Fixes:
  + CVE-2026-0877: Mitigation bypass in the DOM: Security component
  + CVE-2026-0878: Sandbox escape due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2026-0879: Sandbox escape due to incorrect boundary conditions in the Graphics component
  + CVE-2026-0880: Sandbox escape due to integer overflow in the Graphics component
  + CVE-2026-0881: Sandbox escape in the Messaging System component
  + CVE-2026-0882: Use-after-free in the IPC component
  + CVE-2026-0883: Information disclosure in the Networking component
  + CVE-2026-0884: Use-after-free in the JavaScript Engine component
  + CVE-2026-0885: Use-after-free in the JavaScript: GC component
  + CVE-2026-0886: Incorrect boundary conditions in the Graphics component
  + CVE-2026-0887: Clickjacking issue, information disclosure in the PDF Viewer component
  + CVE-2026-0888: Information disclosure in the XML component
  + CVE-2026-0889: Denial-of-service in the DOM: Service Workers component
  + CVE-2026-0890: Spoofing issue in the DOM: Copy & Paste and Drag & Drop component
  + CVE-2026-0891: Memory safety bugs fixed in Firefox ESR 140.7, Thunderbird ESR 140.7, Firefox 147 and Thunderbird 147
  + CVE-2026-0892: Memory safety bugs fixed in Firefox 147 and Thunderbird 147

* Sat Dec 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 146.0.1-alt1
- New version (146.0.1).
- Fixes:
  + CVE-2025-14860: Use-after-free in the Disability Access APIs component
  + CVE-2025-14861: Memory safety bugs fixed in Firefox 146.0.1

* Thu Dec 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 146.0-alt1
- New version (146.0).
- Fixes:
  + CVE-2025-14321: Use-after-free in the WebRTC: Signaling component
  + CVE-2025-14322: Sandbox escape due to incorrect boundary conditions in the Graphics: CanvasWebGL component
  + CVE-2025-14323: Privilege escalation in the DOM: Notifications component
  + CVE-2025-14324: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2025-14325: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2025-14326: Use-after-free in the Audio/Video: GMP component
  + CVE-2025-14327: Spoofing issue in the Downloads Panel component
  + CVE-2025-14328: Privilege escalation in the Netmonitor component
  + CVE-2025-14329: Privilege escalation in the Netmonitor component
  + CVE-2025-14330: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2025-14331: Same-origin policy bypass in the Request Handling component
  + CVE-2025-14332: Memory safety bugs fixed in Firefox 146 and Thunderbird 146
  + CVE-2025-14333: Memory safety bugs fixed in Firefox ESR 140.6, Thunderbird ESR 140.6, Firefox 146 and Thunderbird 146

* Fri Nov 21 2025 Ajrat Makhmutov <rauty@altlinux.org> 145.0.1-alt1
- New version (145.0.1).

* Wed Nov 12 2025 Ajrat Makhmutov <rauty@altlinux.org> 145.0-alt1
- New version (145.0).
- Fixes:
  + CVE-2025-13021: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2025-13022: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2025-13012: Race condition in the Graphics component
  + CVE-2025-13023: Sandbox escape due to incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2025-13016: Incorrect boundary conditions in the JavaScript: WebAssembly component
  + CVE-2025-13024: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2025-13025: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2025-13026: Sandbox escape due to incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2025-13017: Same-origin policy bypass in the DOM: Notifications component
  + CVE-2025-13018: Mitigation bypass in the DOM: Security component
  + CVE-2025-13019: Same-origin policy bypass in the DOM: Workers component
  + CVE-2025-13013: Mitigation bypass in the DOM: Core & HTML component
  + CVE-2025-13020: Use-after-free in the WebRTC: Audio/Video component
  + CVE-2025-13014: Use-after-free in the Audio/Video component
  + CVE-2025-13015: Spoofing issue in Firefox
  + CVE-2025-13027: Memory safety bugs fixed in Firefox 145 and Thunderbird 145

* Wed Oct 29 2025 Ajrat Makhmutov <rauty@altlinux.org> 144.0.2-alt1
- New version (144.0.2).
- Fixes:
  + CVE-2025-12380: Use-after-free in WebGPU internals triggered from a compromised child process

* Wed Oct 15 2025 Ajrat Makhmutov <rauty@altlinux.org> 144.0-alt1
- New version (144.0).
- Fixes:
  + CVE-2025-11708: Use-after-free in MediaTrackGraphImpl::GetInstance()
  + CVE-2025-11709: Out of bounds read/write in a privileged process triggered by WebGL textures
  + CVE-2025-11710: Cross-process information leaked due to malicious IPC messages
  + CVE-2025-11711: Some non-writable Object properties could be modified
  + CVE-2025-11716: Sandboxed iframes allowed links to open in external apps (Android only)
  + CVE-2025-11717: The password edit screen was not hidden in Android card view
  + CVE-2025-11712: An OBJECT tag type attribute overrode browser behavior on web resources without a content-type
  + CVE-2025-11718: Address bar could be spoofed on Android using visibilitychange
  + CVE-2025-11713: Potential user-assisted code execution in "Copy as cURL" command
  + CVE-2025-11719: Use-after-free caused by the native messaging web extension API on Windows
  + CVE-2025-11720: Spoofing risk in Android custom tabs
  + CVE-2025-11714: Memory safety bugs fixed in Firefox ESR 115.29, Firefox ESR 140.4, Thunderbird ESR 140.4, Firefox 144 and Thunderbird 144
  + CVE-2025-11715: Memory safety bugs fixed in Firefox ESR 140.4, Thunderbird ESR 140.4, Firefox 144 and Thunderbird 144
  + CVE-2025-11721: Memory safety bug fixed in Firefox 144 and Thunderbird 144

* Sun Oct 12 2025 Ajrat Makhmutov <rauty@altlinux.org> 143.0.4-alt1
- New version (143.0.4).

* Thu Oct 02 2025 Ajrat Makhmutov <rauty@altlinux.org> 143.0.3-alt1
- New version (143.0.3).
- Fix the new_argv to match the standard argv
  format in the wrapper (Closes: 56190).
- Fixes:
  + CVE-2025-11152: Sandbox escape due to integer overflow in the Graphics: Canvas2D component
  + CVE-2025-11153: JIT miscompilation in the JavaScript Engine: JIT component

* Wed Sep 17 2025 Ajrat Makhmutov <rauty@altlinux.org> 143.0-alt1
- New version (143.0).
- Fixes:
  + CVE-2025-10527: Sandbox escape due to use-after-free in the Graphics: Canvas2D component
  + CVE-2025-10528: Sandbox escape due to undefined behavior, invalid pointer in the Graphics: Canvas2D component
  + CVE-2025-10529: Same-origin policy bypass in the Layout component
  + CVE-2025-10530: Spoofing issue in the WebAuthn component in Firefox for Android
  + CVE-2025-10531: Mitigation bypass in the Web Compatibility: Tooling component
  + CVE-2025-10532: Incorrect boundary conditions in the JavaScript: GC component
  + CVE-2025-10533: Integer overflow in the SVG component
  + CVE-2025-10534: Spoofing issue in the Site Permissions component
  + CVE-2025-10535: Information disclosure, mitigation bypass in the Privacy component in Firefox for Android
  + CVE-2025-10536: Information disclosure in the Networking: Cache component
  + CVE-2025-10537: Memory safety bugs fixed in Firefox ESR 140.3, Thunderbird ESR 140.3, Firefox 143 and Thunderbird 143

* Fri Aug 29 2025 Ajrat Makhmutov <rauty@altlinux.org> 142.0.1-alt1
- New version (142.0.1).

* Tue Aug 19 2025 Ajrat Makhmutov <rauty@altlinux.org> 142.0-alt1
- New version (142.0).
- Fixes:
  + CVE-2025-9179: Sandbox escape due to invalid pointer in the Audio/Video: GMP component
  + CVE-2025-9180: Same-origin policy bypass in the Graphics: Canvas2D component
  + CVE-2025-9181: Uninitialized memory in the JavaScript Engine component
  + CVE-2025-9186: Spoofing issue in the Address Bar component of Firefox Focus for Android
  + CVE-2025-9182: Denial-of-service due to out-of-memory in the Graphics: WebRender component
  + CVE-2025-9183: Spoofing issue in the Address Bar component
  + CVE-2025-9187: Memory safety bugs fixed in Firefox 142 and Thunderbird 142
  + CVE-2025-9184: Memory safety bugs fixed in Firefox ESR 140.2, Thunderbird ESR 140.2, Firefox 142 and Thunderbird 142
  + CVE-2025-9185: Memory safety bugs fixed in Firefox ESR 115.27, Firefox ESR 128.14, Thunderbird ESR 128.14, Firefox ESR 140.2, Thunderbird ESR 140.2, Firefox 142 and Thunderbird 142

* Thu Aug 07 2025 Ajrat Makhmutov <rauty@altlinux.org> 141.0.3-alt1
- New version (141.0.3).

* Wed Aug 06 2025 Ajrat Makhmutov <rauty@altlinux.org> 141.0.2-alt1
- New version (141.0.2).

* Tue Jul 29 2025 Ajrat Makhmutov <rauty@altlinux.org> 141.0-alt1
- New version (141.0).
- Fixes:
  + CVE-2025-8027: JavaScript engine only wrote partial return value to stack
  + CVE-2025-8028: Large branch table could lead to truncated instruction
  + CVE-2025-8041: Incorrect URL truncation in Firefox for Android
  + CVE-2025-8042: Sandboxed iframe could start downloads
  + CVE-2025-8029: javascript: URLs executed on object and embed tags
  + CVE-2025-8036: DNS rebinding circumvents CORS
  + CVE-2025-8037: Nameless cookies shadow secure cookies
  + CVE-2025-8030: Potential user-assisted code execution in "Copy as cURL" command
  + CVE-2025-8043: Incorrect URL truncation
  + CVE-2025-8031: Incorrect URL stripping in CSP reports
  + CVE-2025-8032: XSLT documents could bypass CSP
  + CVE-2025-8038: CSP frame-src was not correctly enforced for paths
  + CVE-2025-8039: Search terms persisted in URL bar
  + CVE-2025-8033: Incorrect JavaScript state machine for generators
  + CVE-2025-8044: Memory safety bugs fixed in Firefox 141 and Thunderbird 141
  + CVE-2025-8034: Memory safety bugs fixed in Firefox ESR 115.26, Firefox ESR 128.13, Thunderbird ESR 128.13, Firefox ESR 140.1, Thunderbird ESR 140.1, Firefox 141 and Thunderbird 141
  + CVE-2025-8040: Memory safety bugs fixed in Firefox ESR 140.1, Thunderbird ESR 140.1, Firefox 141 and Thunderbird 141
  + CVE-2025-8035: Memory safety bugs fixed in Firefox ESR 128.13, Thunderbird ESR 128.13, Firefox ESR 140.1, Thunderbird ESR 140.1, Firefox 141 and Thunderbird 141

* Thu Jul 10 2025 Ajrat Makhmutov <rauty@altlinux.org> 140.0.4-alt1
- New version (140.0.4).
- Terminate buggy unfinished D&D operation as DragDrop (closes: 54713).

* Sat Jun 28 2025 Ajrat Makhmutov <rauty@altlinux.org> 140.0.2-alt1
- New version (140.0.2).

* Thu Jun 26 2025 Ajrat Makhmutov <rauty@altlinux.org> 140.0-alt1
- New version (140.0).
- Security fixes:
  + CVE-2025-6424: Use-after-free in FontFaceSet
  + CVE-2025-6425: The WebCompat WebExtension shipped with Firefox exposed a persistent UUID
  + CVE-2025-6426: No warning when opening executable terminal files on macOS
  + CVE-2025-6427: connect-src Content Security Policy restriction could be bypassed
  + CVE-2025-6428: Firefox for Android opened URLs specified in a link querystring parameter
  + CVE-2025-6429: Incorrect parsing of URLs could have allowed embedding of youtube.com
  + CVE-2025-6430: Content-Disposition header ignored when a file is included in an embed or object tag
  + CVE-2025-6431: The prompt in Firefox for Android that asks before opening a link in an external application could be bypassed
  + CVE-2025-6432: DNS Requests leaked outside of a configured SOCKS proxy
  + CVE-2025-6433: WebAuthn would allow a user to sign a challenge on a webpage with an invalid TLS certificate
  + CVE-2025-6434: HTTPS-Only exception screen lacked anti-clickjacking delay
  + CVE-2025-6435: Save as in Devtools could download files without sanitizing the extension
  + CVE-2025-6436: Memory safety bugs fixed in Firefox 140 and Thunderbird 140

* Tue Jun 10 2025 Ajrat Makhmutov <rauty@altlinux.org> 139.0.4-alt1
- New version (139.0.4).
- Security fixes:
  + CVE-2025-49709: Memory corruption in canvas surfaces
  + CVE-2025-49710: Integer overflow in OrderedHashTable

* Sat May 31 2025 Ajrat Makhmutov <rauty@altlinux.org> 139.0.1-alt1
- New version (139.0.1).
- Fix FTBFS: exclude i586 arch due to idle time limit exceeded.
- Security fixes:
  + MFSA-TMP-2025-0001: Double-free in libvpx encoder
  + CVE-2025-5263: Error handling for script execution was incorrectly isolated from web content
  + CVE-2025-5264: Potential local code execution in "Copy as cURL" command
  + CVE-2025-5265: Potential local code execution in "Copy as cURL" command
  + CVE-2025-5266: Script element events leaked cross-origin resource status
  + CVE-2025-5270: SNI was sometimes unencrypted
  + CVE-2025-5271: Devtools' preview ignored CSP headers
  + CVE-2025-5267: Clickjacking vulnerability could have led to leaking saved payment card details
  + CVE-2025-5268: Memory safety bugs fixed in Firefox 139, Thunderbird 139, Firefox ESR 128.11, and Thunderbird 128.11
  + CVE-2025-5272: Memory safety bugs fixed in Firefox 139 and Thunderbird 139

* Sun May 18 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0.4-alt1
- New version (138.0.4).
- Security fixes:
  + CVE-2025-4920: Out-of-bounds access when resolving Promise objects
  + CVE-2025-4921: Out-of-bounds access when optimizing linear sums

* Wed May 14 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0.3-alt1
- New version (138.0.3).
- Migrate to new git repository.
- Add VCS tag.

* Sun May 04 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0.1-alt1
- New version (138.0.1).
- Disable sponsored shortcuts on the New Tab page.
- Security fixes:
  + CVE-2025-2817: Privilege escalation in Firefox Updater
  + CVE-2025-4082: WebGL shader attribute memory corruption in Firefox for macOS
  + CVE-2025-4083: Process isolation bypass using "javascript:" URI links in cross-origin frames
  + CVE-2025-4085: Potential information leakage and privilege escalation in UITour actor
  + CVE-2025-4086: Specially crafted filename could be used to obscure download type
  + CVE-2025-4087: Unsafe attribute access during XPath parsing
  + CVE-2025-4088: Cross-site request forgery via storage access API redirects
  + CVE-2025-4089: Potential local code execution in "copy as cURL" command
  + CVE-2025-4090: Leaked library paths in Firefox for Android
  + CVE-2025-4091: Memory safety bugs fixed in Firefox 138, Thunderbird 138, Firefox ESR 128.10, and Thunderbird 128.10
  + CVE-2025-4092: Memory safety bugs fixed in Firefox 138 and Thunderbird 138

* Tue Apr 15 2025 Ajrat Makhmutov <rauty@altlinux.org> 137.0.2-alt1
- New version (137.0.2).
- Security fixes:
  + CVE-2025-3608: Race condition in nsHttpTransaction could lead to memory corruption

* Tue Apr 01 2025 Ajrat Makhmutov <rauty@altlinux.org> 137.0-alt1
- New version (137.0).
- Security fixes:
  + CVE-2025-2857: Incorrect handle could lead to sandbox escapes
  + CVE-2025-3028: Use-after-free triggered by XSLTProcessor
  + CVE-2025-3031: JIT optimization bug with different stack slot sizes
  + CVE-2025-3032: Leaking file descriptors from the fork server
  + CVE-2025-3029: URL bar spoofing via non-BMP Unicode characters
  + CVE-2025-3035: Tab title disclosure across pages when using AI chatbot
  + CVE-2025-3033: Opening local .url files could lead to another file being opened
  + CVE-2025-3030: Memory safety bugs fixed in Firefox 137, Thunderbird 137, Firefox ESR 128.9, and Thunderbird 128.9
  + CVE-2025-3034: Memory safety bugs fixed in Firefox 137 and Thunderbird 137

* Tue Mar 18 2025 Ajrat Makhmutov <rauty@altlinux.org> 136.0.2-alt1
- New version (136.0.2).
- Set the MOZ_APP_REMOTINGNAME variable (closes: 52594, 53117).
- Update desktop file.

* Wed Mar 12 2025 Ajrat Makhmutov <rauty@altlinux.org> 136.0.1-alt1
- New version (136.0.1).

* Tue Mar 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 136.0-alt1
- New version (136.0).
- Security fixes:
  + CVE-2025-1930: AudioIPC StreamData could trigger a use-after-free in the Browser process
  + CVE-2025-1939: Tapjacking in Android Custom Tabs using transition animations
  + CVE-2025-1931: Use-after-free in WebTransportChild
  + CVE-2025-1932: Inconsistent comparator in XSLT sorting led to out-of-bounds access
  + CVE-2025-1933: JIT corruption of WASM i32 return values on 64-bit CPUs
  + CVE-2025-1940: Android Intent confirmation prompt tapjacking using Select options
  + CVE-2024-9956: Passkey phishing within Bluetooth range
  + CVE-2025-1934: Unexpected GC during RegExp bailout processing
  + CVE-2025-1941: Lock screen setting bypass in Firefox Focus for Android
  + CVE-2025-1942: Disclosure of uninitialized memory when .toUpperCase() causes string to get longer
  + CVE-2025-1935: Clickjacking the registerProtocolHandler info-bar
  + CVE-2025-1936: Adding %%00 and a fake extension to a jar: URL changed the interpretation of the contents
  + CVE-2025-1937: Memory safety bugs fixed in Firefox 136, Thunderbird 136, Firefox ESR 115.21, Firefox ESR 128.8, and Thunderbird 128.8
  + CVE-2025-1938: Memory safety bugs fixed in Firefox 136, Thunderbird 136, Firefox ESR 128.8, and Thunderbird 128.8
  + CVE-2025-1943: Memory safety bugs fixed in Firefox 136 and Thunderbird 136

* Wed Feb 19 2025 Ajrat Makhmutov <rauty@altlinux.org> 135.0.1-alt1
- New version (135.0.1).
- Security fixes:
  + CVE-2025-1414: Memory safety bugs fixed in Firefox 135.0.1

* Mon Feb 10 2025 Ajrat Makhmutov <rauty@altlinux.org> 135.0-alt1
- New version (135.0).
- Security fixes:
  + CVE-2025-1009: Use-after-free in XSLT
  + CVE-2025-1010: Use-after-free in Custom Highlight
  + CVE-2025-1018: Fullscreen notification is not displayed when fullscreen is re-requested
  + CVE-2025-1011: A bug in WebAssembly code generation could result in a crash
  + CVE-2025-1012: Use-after-free during concurrent delazification
  + CVE-2025-1019: Fullscreen notification not properly displayed
  + CVE-2025-1013: Potential opening of private browsing tabs in normal browsing windows
  + CVE-2025-1014: Certificate length was not properly checked
  + CVE-2025-1016: Memory safety bugs fixed in Firefox 135, Thunderbird 135, Firefox ESR 115.20, Firefox ESR 128.7, Thunderbird 115.20, and Thunderbird 128.7
  + CVE-2025-1017: Memory safety bugs fixed in Firefox 135, Thunderbird 135, Firefox ESR 128.7, and Thunderbird 128.7
  + CVE-2025-1020: Memory safety bugs fixed in Firefox 135 and Thunderbird 135

* Fri Jan 24 2025 Ajrat Makhmutov <rauty@altlinux.org> 134.0.2-alt1
- New version (134.0.2).

* Tue Jan 14 2025 Ajrat Makhmutov <rauty@altlinux.org> 134.0.1-alt1
- New version (134.0.1).

* Thu Jan 09 2025 Ajrat Makhmutov <rauty@altlinux.org> 134.0-alt1
- New version (134.0).
- Security fixes:
  + CVE-2025-0244: Address bar spoofing using an invalid protocol scheme on Firefox for Android
  + CVE-2025-0245: Lock screen setting bypass in Firefox Focus for Android
  + CVE-2025-0246: Address bar spoofing using an invalid protocol scheme on Firefox for Android
  + CVE-2025-0237: WebChannel APIs susceptible to confused deputy attack
  + CVE-2025-0238: Use-after-free when breaking lines in text
  + CVE-2025-0239: Alt-Svc ALPN validation failure when redirected
  + CVE-2025-0240: Compartment mismatch when parsing JavaScript JSON module
  + CVE-2025-0241: Memory corruption when using JavaScript Text Segmentation
  + CVE-2025-0242: Memory safety bugs fixed in Firefox 134, Thunderbird 134, Firefox ESR 115.19, Firefox ESR 128.6, Thunderbird 115.19, and Thunderbird 128.6
  + CVE-2025-0243: Memory safety bugs fixed in Firefox 134, Thunderbird 134, Firefox ESR 128.6, and Thunderbird 128.6
  + CVE-2025-0247: Memory safety bugs fixed in Firefox 134 and Thunderbird 134

* Fri Dec 20 2024 Ajrat Makhmutov <rauty@altlinux.org> 133.0.3-alt1
- New version (133.0.3).
- Fix FTBFS with python 3.12.8.

* Thu Nov 28 2024 Ajrat Makhmutov <rauty@altlinux.org> 133.0.0-alt1
- New version (133.0.0).
- Security fixes:
  + CVE-2024-11691: Out-of-bounds write in Apple GPU drivers via WebGL
  + CVE-2024-11700: Potential Tapjacking Exploit for Intent Confirmation on Android
  + CVE-2024-11692: Select list elements could be shown over another site
  + CVE-2024-11701: Misleading Address Bar State During Navigation Interruption
  + CVE-2024-11702: Inadequate Clipboard Protection in Private Browsing Mode on Android
  + CVE-2024-11693: Download Protections were bypassed by .library-ms files on Windows
  + CVE-2024-11694: CSP Bypass and XSS Exposure via Web Compatibility Shims
  + CVE-2024-11695: URL Bar Spoofing via Manipulated Punycode and Whitespace Characters
  + CVE-2024-11703: Password access without authentication via PIN bypass on Android
  + CVE-2024-11696: Unhandled Exception in Add-on Signature Verification
  + CVE-2024-11697: Improper Keypress Handling in Executable File Confirmation Dialog
  + CVE-2024-11704: Potential Double-Free Vulnerability in PKCS#7 Decryption Handling
  + CVE-2024-11698: Fullscreen Lock-Up When Modal Dialog Interrupts Transition on macOS
  + CVE-2024-11705: Null Pointer Dereference in NSC_DeriveKey
  + CVE-2024-11706: Null Pointer Dereference in PKCS#12 Utility
  + CVE-2024-11708: Data race with PlaybackParams
  + CVE-2024-11699: Memory safety bugs fixed in Firefox 133, Firefox ESR 128.5, and Thunderbird 128.5

* Sat Nov 16 2024 Ajrat Makhmutov <rauty@altlinux.org> 132.0.2-alt1
- New version (132.0.2).

* Sat Nov 09 2024 Ajrat Makhmutov <rauty@altlinux.org> 132.0.1-alt1
- New version (132.0.1).

* Wed Oct 30 2024 Ajrat Makhmutov <rauty@altlinux.org> 132.0.0-alt1
- New version (132.0.0).
- Security fixes:
  + CVE-2024-10458: Permission leak via embed or object elements
  + CVE-2024-10459: Use-after-free in layout with accessibility
  + CVE-2024-10460: Confusing display of origin for external protocol handler prompt
  + CVE-2024-10461: XSS due to Content-Disposition being ignored in multipart/x-mixed-replace response
  + CVE-2024-10462: Origin of permission prompt could be spoofed by long URL
  + CVE-2024-10463: Cross origin video frame leak
  + CVE-2024-10468: Race conditions in IndexedDB
  + CVE-2024-10464: History interface could have been used to cause a Denial of Service condition in the browser
  + CVE-2024-10465: Clipboard "paste" button persisted across tabs
  + CVE-2024-10466: DOM push subscription message could hang Firefox
  + CVE-2024-10467: Memory safety bugs fixed in Firefox 132, Thunderbird 132, Firefox ESR 128.4, and Thunderbird 128.4

* Tue Oct 22 2024 Ajrat Makhmutov <rauty@altlinux.org> 131.0.3-alt1
- New version (131.0.3).
- Add a Russian translation to a desktop file.
- Security fixes:
  + CVE-2024-9936: Undefined behavior in selection node cache

* Wed Oct 09 2024 Ajrat Makhmutov <rauty@altlinux.org> 131.0.2-alt1
- New version (131.0.2).
- Security fixes:
  + CVE-2024-9680: Use-after-free in Animation timeline

* Fri Oct 04 2024 Ajrat Makhmutov <rauty@altlinux.org> 131.0.0-alt1
- New version (131.0.0).
- Add the WM_CLASS setting directly in the app launcher (closes: 51627).
- Stop unsetting the DISPLAY variable in the app launcher (closes: 51569).
- Security fixes:
  + CVE-2024-9391: Prevent users from exiting full-screen mode in Firefox Focus for Android
  + CVE-2024-9392: Compromised content process can bypass site isolation
  + CVE-2024-9393: Cross-origin access to PDF contents through multipart responses
  + CVE-2024-9394: Cross-origin access to JSON contents through multipart responses
  + CVE-2024-9395: Specially crafted filename could be used to obscure download type
  + CVE-2024-9396: Potential memory corruption may occur when cloning certain objects
  + CVE-2024-9397: Potential directory upload bypass via clickjacking
  + CVE-2024-9398: External protocol handlers could be enumerated via popups
  + CVE-2024-9399: Specially crafted WebTransport requests could lead to denial of service
  + CVE-2024-9400: Potential memory corruption during JIT compilation
  + CVE-2024-9401: Memory safety bugs fixed in Firefox 131, Firefox ESR 115.16, Firefox ESR 128.3, Thunderbird 131, and Thunderbird 128.3
  + CVE-2024-9402: Memory safety bugs fixed in Firefox 131, Firefox ESR 128.3, Thunderbird 131, and Thunderbird 128.3
  + CVE-2024-9403: Memory safety bugs fixed in Firefox 131 and Thunderbird 131

* Thu Sep 19 2024 Ajrat Makhmutov <rauty@altlinux.org> 130.0.1-alt1
- New version (130.0.1).

* Sat Sep 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 130.0-alt1
- New version (130.0).
- Security fixes:
  + CVE-2024-8385: WASM type confusion involving ArrayTypes
  + CVE-2024-8381: Type confusion when looking up a property name in a "with" block
  + CVE-2024-8388: Fullscreen notice on Android could be hidden under various panels and OS prompts
  + CVE-2024-8382: Internal event interfaces were exposed to web content when browser EventHandler listener callbacks ran
  + CVE-2024-8383: Firefox did not ask before openings news: links in an external application
  + CVE-2024-8384: Garbage collection could mis-color cross-compartment objects in OOM conditions
  + CVE-2024-8386: SelectElements could be shown over another site if popups are allowed
  + CVE-2024-8387: Memory safety bugs fixed in Firefox 130, Firefox ESR 128.2, and Thunderbird 128.2
  + CVE-2024-8389: Memory safety bugs fixed in Firefox 130

* Tue Aug 20 2024 Ajrat Makhmutov <rauty@altlinux.org> 129.0.2-alt1
- New version (129.0.2).

* Sun Aug 18 2024 Ajrat Makhmutov <rauty@altlinux.org> 129.0.1-alt1
- New version (129.0.1).

* Wed Aug 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 129.0-alt1
- New version (129.0).
- Security fixes:
  + CVE-2024-7518: Fullscreen notification dialog can be obscured by document content
  + CVE-2024-7519: Out of bounds memory access in graphics shared memory handling
  + CVE-2024-7520: Type confusion in WebAssembly
  + CVE-2024-7521: Incomplete WebAssembly exception handing
  + CVE-2024-7522: Out of bounds read in editor component
  + CVE-2024-7523: Document content could partially obscure security prompts
  + CVE-2024-7524: CSP strict-dynamic bypass using web-compatibility shims
  + CVE-2024-7525: Missing permission check when creating a StreamFilter
  + CVE-2024-7526: Uninitialized memory used by WebGL
  + CVE-2024-7527: Use-after-free in JavaScript garbage collection
  + CVE-2024-7528: Use-after-free in IndexedDB
  + CVE-2024-7529: Document content could partially obscure security prompts
  + CVE-2024-7530: Use-after-free in JavaScript code coverage collection
  + CVE-2024-7531: PK11_Encrypt using CKM_CHACHA20 can reveal plaintext on Intel Sandy Bridge machines

* Fri Jul 26 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0.3-alt1
- New version (128.0.3).
- Correct the changelog for 128.0-alt2.
- Add support for the i586 architecture.

* Tue Jul 23 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0.2-alt1
- New version (128.0.2).

* Tue Jul 16 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0-alt2
- Use the cbindgen from sisyphus for build.

* Tue Jul 09 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0-alt1
- New version (128.0).
- Security fixes:
  + CVE-2024-6605: Firefox Android missed activation delay to prevent tapjacking
  + CVE-2024-6606: Out-of-bounds read in clipboard component
  + CVE-2024-6607: Leaving pointerlock by pressing the escape key could be prevented
  + CVE-2024-6608: Cursor could be moved out of the viewport using pointerlock.
  + CVE-2024-6609: Memory corruption in NSS
  + CVE-2024-6610: Form validation popups could block exiting full-screen mode
  + CVE-2024-6600: Memory corruption in WebGL API
  + CVE-2024-6601: Race condition in permission assignment
  + CVE-2024-6602: Memory corruption in NSS
  + CVE-2024-6603: Memory corruption in thread creation
  + CVE-2024-6611: Incorrect handling of SameSite cookies
  + CVE-2024-6612: CSP violation leakage when using devtools
  + CVE-2024-6613: Incorrect listing of stack frames
  + CVE-2024-6614: Incorrect listing of stack frames
  + CVE-2024-6604: Memory safety bugs fixed in Firefox 128, Firefox ESR 115.13, and Thunderbird 115.13
  + CVE-2024-6615: Memory safety bugs fixed in Firefox 128

* Wed Jun 26 2024 Ajrat Makhmutov <rauty@altlinux.org> 127.0.2-alt1
- New version (127.0.2).
- Fix desktop file: change window name to "firefox" in XORG (closes: 49071).

* Fri Jun 21 2024 Ajrat Makhmutov <rauty@altlinux.org> 127.0.1-alt1
- New version (127.0.1).

* Tue Jun 11 2024 Ajrat Makhmutov <rauty@altlinux.org> 127.0-alt1
- New version (127.0).
- Security fixes:
  + CVE-2024-5687: An incorrect principal could have been used when opening new tabs
  + CVE-2024-5688: Use-after-free in JavaScript object transplant
  + CVE-2024-5689: User confusion and possible phishing vector via Firefox Screenshots
  + CVE-2024-5690: External protocol handlers leaked by timing attack
  + CVE-2024-5691: Sandboxed iframes were able to bypass sandbox restrictions to open a new window
  + CVE-2024-5692: Bypass of file name restrictions during saving
  + CVE-2024-5693: Cross-Origin Image leak via Offscreen Canvas
  + CVE-2024-5694: Use-after-free in JavaScript Strings
  + CVE-2024-5695: Memory Corruption using allocation using out-of-memory conditions
  + CVE-2024-5696: Memory Corruption in Text Fragments
  + CVE-2024-5697: Website was able to detect when Firefox was taking a screenshot of them
  + CVE-2024-5698: Data-list could have overlaid address bar
  + CVE-2024-5699: Cookie prefixes not treated as case-sensitive
  + CVE-2024-5700: Memory safety bugs fixed in Firefox 127, Firefox ESR 115.12, and Thunderbird 115.12
  + CVE-2024-5701: Memory safety bugs fixed in Firefox 127

* Wed May 29 2024 Ajrat Makhmutov <rauty@altlinux.org> 126.0.1-alt1
- New version (126.0.1).
- Package firefox-config-privacy for firefox architectures only.

* Fri May 17 2024 Ajrat Makhmutov <rauty@altlinux.org> 126.0-alt2
- Update encoding_rs to 0.8.34 to deal with rustc changes.

* Tue May 14 2024 Ajrat Makhmutov <rauty@altlinux.org> 126.0-alt1
- New version (126.0).
- Security fixes:
  + CVE-2024-4764: Use-after-free when audio input connected with multiple consumers
  + CVE-2024-4367: Arbitrary JavaScript execution in PDF.js
  + CVE-2024-4765: Web application manifests could have been overwritten via hash collision
  + CVE-2024-4766: Fullscreen notification could have been obscured on Firefox for Android
  + CVE-2024-4767: IndexedDB files retained in private browsing mode
  + CVE-2024-4768: Potential permissions request bypass via clickjacking
  + CVE-2024-4769: Cross-origin responses could be distinguished between script and non-script content-types
  + CVE-2024-4770: Use-after-free could occur when printing to PDF
  + CVE-2024-4771: Failed allocation could lead to use-after-free
  + CVE-2024-4772: Use of insecure rand() function to generate nonce
  + CVE-2024-4773: URL bar could be cleared after network error
  + CVE-2024-4774: Undefined behavior in ShmemCharMapHashEntry()
  + CVE-2024-4775: Invalid memory access in the built-in profiler
  + CVE-2024-4776: Window may remain disabled after file dialog is shown in full-screen
  + CVE-2024-4777: Memory safety bugs fixed in Firefox 126, Firefox ESR 115.11, and Thunderbird 115.11
  + CVE-2024-4778: Memory safety bugs fixed in Firefox 126

* Tue Apr 30 2024 Ajrat Makhmutov <rauty@altlinux.org> 125.0.3-alt1
- New version (125.0.3).

* Tue Apr 23 2024 Ajrat Makhmutov <rauty@altlinux.org> 125.0.2-alt1
- New version (125.0.2).

* Wed Apr 17 2024 Ajrat Makhmutov <rauty@altlinux.org> 125.0.1-alt1
- New version (125.0.1).
- Update description (closes: 49990).
- Enable VAAPI.
- Security fixes:
  + CVE-2024-3852: GetBoundName in the JIT returned the wrong object
  + CVE-2024-3853: Use-after-free if garbage collection runs during realm initialization
  + CVE-2024-3854: Out-of-bounds-read after mis-optimized switch statement
  + CVE-2024-3855: Incorrect JIT optimization of MSubstr leads to out-of-bounds reads
  + CVE-2024-3856: Use-after-free in WASM garbage collection
  + CVE-2024-3857: Incorrect JITting of arguments led to use-after-free during garbage collection
  + CVE-2024-3858: Corrupt pointer dereference in js::CheckTracedThing<js::Shape>
  + CVE-2024-3859: Integer-overflow led to out-of-bounds-read in the OpenType sanitizer
  + CVE-2024-3860: Crash when tracing empty shape lists
  + CVE-2024-3861: Potential use-after-free due to AlignedBuffer self-move
  + CVE-2024-3862: Potential use of uninitialized memory in MarkStack assignment operator on self-assignment
  + CVE-2024-3863: Download Protections were bypassed by .xrm-ms files on Windows
  + CVE-2024-3302: Denial of Service using HTTP/2 CONTINUATION frames
  + CVE-2024-3864: Memory safety bug fixed in Firefox 125, Firefox ESR 115.10, and Thunderbird 115.10
  + CVE-2024-3865: Memory safety bugs fixed in Firefox 125

* Wed Apr 03 2024 Ajrat Makhmutov <rauty@altlinux.org> 124.0.2-alt1
- New release (124.0.2).

* Tue Apr 02 2024 Ajrat Makhmutov <rauty@altlinux.org> 124.0.1-alt2
- Really updated to 124.0.1 this time (closes: 49859).
- Security fixes:
  + CVE-2024-29943: Out-of-bounds access via Range Analysis bypass
  + CVE-2024-29944: Privileged JavaScript Execution via Event Handlers

* Tue Mar 26 2024 Ajrat Makhmutov <rauty@altlinux.org> 124.0.1-alt1
- Version 124.0 is still here. A mistake was made by the maintainer
  and the source code was not updated. The changelog has been edited.

* Wed Mar 20 2024 Alexey Gladkov <legion@altlinux.ru> 124.0-alt1
- New release (124.0).
- Security fixes:
  + CVE-2024-2605: Windows Error Reporter could be used as a Sandbox escape vector
  + CVE-2024-2606: Mishandling of WASM register values
  + CVE-2024-2607: JIT code failed to save return registers on Armv7-A
  + CVE-2024-2608: Integer overflow could have led to out of bounds write
  + CVE-2023-5388: NSS susceptible to timing attack against RSA decryption
  + CVE-2024-2609: Permission prompt input delay could expire when not in focus
  + CVE-2024-2610: Improper handling of html and body tags enabled CSP nonce leakage
  + CVE-2024-2611: Clickjacking vulnerability could have led to a user accidentally granting permissions
  + CVE-2024-2612: Self referencing object could have potentially led to a use-after-free
  + CVE-2024-2613: Improper handling of QUIC ACK frame data could have led to OOM
  + CVE-2024-2614: Memory safety bugs fixed in Firefox 124, Firefox ESR 115.9, and Thunderbird 115.9
  + CVE-2024-2615: Memory safety bugs fixed in Firefox 124

* Wed Mar 06 2024 Alexey Gladkov <legion@altlinux.ru> 123.0.1-alt1
- New release (123.0.1).

* Sat Feb 24 2024 Alexey Gladkov <legion@altlinux.ru> 123.0-alt1
- New release (123.0).
- Security fixes:
  + CVE-2024-1546: Out-of-bounds memory read in networking channels
  + CVE-2024-1547: Alert dialog could have been spoofed on another site
  + CVE-2024-1554: fetch could be used to effect cache poisoning
  + CVE-2024-1548: Fullscreen Notification could have been hidden by select element
  + CVE-2024-1549: Custom cursor could obscure the permission dialog
  + CVE-2024-1550: Mouse cursor re-positioned unexpectedly could have led to unintended permission grants
  + CVE-2024-1551: Multipart HTTP Responses would accept the Set-Cookie header in response parts
  + CVE-2024-1555: SameSite cookies were not properly respected when opening a website from an external browser
  + CVE-2024-1556: Invalid memory access in the built-in profiler
  + CVE-2024-1552: Incorrect code generation on 32-bit ARM devices
  + CVE-2024-1553: Memory safety bugs fixed in Firefox 123, Firefox ESR 115.8, and Thunderbird 115.8
  + CVE-2024-1557: Memory safety bugs fixed in Firefox 123

* Thu Feb 08 2024 Alexey Gladkov <legion@altlinux.ru> 122.0.1-alt1
- New release (122.0.1).

* Tue Jan 23 2024 Alexey Gladkov <legion@altlinux.ru> 122.0-alt1
- New release (122.0).
- Security fixes:
  + CVE-2024-0741: Out of bounds write in ANGLE
  + CVE-2024-0742: Failure to update user input timestamp
  + CVE-2024-0743: Crash in NSS TLS method
  + CVE-2024-0744: Wild pointer dereference in JavaScript
  + CVE-2024-0745: Stack buffer overflow in WebAudio
  + CVE-2024-0746: Crash when listing printers on Linux
  + CVE-2024-0747: Bypass of Content Security Policy when directive unsafe-inline was set
  + CVE-2024-0748: Compromised content process could modify document URI
  + CVE-2024-0749: Phishing site popup could show local origin in address bar
  + CVE-2024-0750: Potential permissions request bypass via clickjacking
  + CVE-2024-0751: Privilege escalation through devtools
  + CVE-2024-0752: Use-after-free could occur when applying update on macOS
  + CVE-2024-0753: HSTS policy on subdomain could bypass policy of upper domain
  + CVE-2024-0754: Crash when using some WASM files in devtools
  + CVE-2024-0755: Memory safety bugs fixed in Firefox 122, Firefox ESR 115.7, and Thunderbird 115.7

* Wed Jan 10 2024 Alexey Gladkov <legion@altlinux.ru> 121.0.1-alt1
- New release (121.0.1).

* Wed Dec 20 2023 Alexey Gladkov <legion@altlinux.ru> 121.0-alt1
- New release (121.0).
- Security fixes:
  + CVE-2023-6856: Heap-buffer-overflow affecting WebGL DrawElementsInstanced method with Mesa VM driver
  + CVE-2023-6135: NSS susceptible to "Minerva" attack
  + CVE-2023-6865: Potential exposure of uninitialized data in EncryptingOutputStream
  + CVE-2023-6857: Symlinks may resolve to smaller than expected buffers
  + CVE-2023-6858: Heap buffer overflow in nsTextFragment
  + CVE-2023-6859: Use-after-free in PR_GetIdentitiesLayer
  + CVE-2023-6866: TypedArrays lack sufficient exception handling
  + CVE-2023-6860: Potential sandbox escape due to VideoBridge lack of texture validation
  + CVE-2023-6867: Clickjacking permission prompts using the popup transition
  + CVE-2023-6861: Heap buffer overflow affected nsWindow::PickerOpen(void) in headless mode
  + CVE-2023-6868: WebPush requests on Firefox for Android did not require VAPID key
  + CVE-2023-6869: Content can paint outside of sandboxed iframe
  + CVE-2023-6870: Android Toast notifications may obscure fullscreen event notifications
  + CVE-2023-6871: Lack of protocol handler warning in some instances
  + CVE-2023-6872: Browsing history leaked to syslogs via GNOME
  + CVE-2023-6863: Undefined behavior in ShutdownObserver()
  + CVE-2023-6864: Memory safety bugs fixed in Firefox 121, Firefox ESR 115.6, and Thunderbird 115.6
  + CVE-2023-6873: Memory safety bugs fixed in Firefox 121

* Fri Dec 01 2023 Alexey Gladkov <legion@altlinux.ru> 120.0.1-alt1
- New release (120.0.1).

* Tue Nov 21 2023 Alexey Gladkov <legion@altlinux.ru> 120.0-alt1
- New release (120.0).
- Security fixes:
  + CVE-2023-6204: Out-of-bound memory access in WebGL2 blitFramebuffer
  + CVE-2023-6205: Use-after-free in MessagePort::Entangled
  + CVE-2023-6206: Clickjacking permission prompts using the fullscreen transition
  + CVE-2023-6207: Use-after-free in ReadableByteStreamQueueEntry::Buffer
  + CVE-2023-6208: Using Selection API would copy contents into X11 primary selection.
  + CVE-2023-6209: Incorrect parsing of relative URLs starting with "///"
  + CVE-2023-6210: Mixed-content resources not blocked in a javascript: pop-up
  + CVE-2023-6211: Clickjacking to load insecure pages in HTTPS-only mode
  + CVE-2023-6212: Memory safety bugs fixed in Firefox 120, Firefox ESR 115.5, and Thunderbird 115.5
  + CVE-2023-6213: Memory safety bugs fixed in Firefox 120

* Mon Nov 13 2023 Alexey Gladkov <legion@altlinux.ru> 119.0.1-alt1
- New release (119.0.1).

* Wed Oct 25 2023 Alexey Gladkov <legion@altlinux.ru> 119.0-alt1
- New release (119.0).
- Security fixes:
  + CVE-2023-5721: Queued up rendering could have allowed websites to clickjack
  + CVE-2023-5722: Cross-Origin size and header leakage
  + CVE-2023-5723: Invalid cookie characters could have led to unexpected errors
  + CVE-2023-5724: Large WebGL draw could have led to a crash
  + CVE-2023-5725: WebExtensions could open arbitrary URLs
  + CVE-2023-5726: Full screen notification obscured by file open dialog on macOS
  + CVE-2023-5727: Download Protections were bypassed by .msix, .msixbundle, .appx, and .appxbundle files on Windows
  + CVE-2023-5728: Improper object tracking during GC in the JavaScript engine could have led to a crash.
  + CVE-2023-5729: Fullscreen notification dialog could have been obscured by WebAuthn prompts
  + CVE-2023-5730: Memory safety bugs fixed in Firefox 119, Firefox ESR 115.4, and Thunderbird 115.4.1
  + CVE-2023-5731: Memory safety bugs fixed in Firefox 119

* Wed Oct 11 2023 Alexey Gladkov <legion@altlinux.ru> 118.0.2-alt1
- New release (118.0.2).
- Security fixes:
  + CVE-2023-5217: Heap buffer overflow in libvpx

* Tue Sep 26 2023 Alexey Gladkov <legion@altlinux.ru> 118.0-alt1
- New release (118.0).
- Security fixes:
  + CVE-2023-5168: Out-of-bounds write in FilterNodeD2D1
  + CVE-2023-5169: Out-of-bounds write in PathOps
  + CVE-2023-5170: Memory leak from a privileged process
  + CVE-2023-5171: Use-after-free in Ion Compiler
  + CVE-2023-5172: Memory Corruption in Ion Hints
  + CVE-2023-5173: Out-of-bounds write in HTTP Alternate Services
  + CVE-2023-5174: Double-free in process spawning on Windows
  + CVE-2023-5175: Use-after-free of ImageBitmap during process shutdown
  + CVE-2023-5176: Memory safety bugs fixed in Firefox 118, Firefox ESR 115.3, and Thunderbird 115.3

* Sat Sep 16 2023 Alexey Gladkov <legion@altlinux.ru> 117.0.1-alt2
- Enforce window name to associate icon and title with window in wayland (ALT#44871).

* Wed Sep 13 2023 Alexey Gladkov <legion@altlinux.ru> 117.0.1-alt1
- New release (117.0.1).
- Security fixes:
  + CVE-2023-4863: Heap buffer overflow in libwebp

* Tue Aug 29 2023 Alexey Gladkov <legion@altlinux.ru> 117.0-alt1
- New release (117.0).
- Security fixes:
  + CVE-2023-4573: Memory corruption in IPC CanvasTranslator
  + CVE-2023-4574: Memory corruption in IPC ColorPickerShownCallback
  + CVE-2023-4575: Memory corruption in IPC FilePickerShownCallback
  + CVE-2023-4576: Integer Overflow in RecordedSourceSurfaceCreation
  + CVE-2023-4577: Memory corruption in JIT UpdateRegExpStatics
  + CVE-2023-4578: Error reporting methods in SpiderMonkey could have triggered an Out of Memory Exception
  + CVE-2023-4579: Persisted search terms were formatted as URLs
  + CVE-2023-4580: Push notifications saved to disk unencrypted
  + CVE-2023-4581: XLL file extensions were downloadable without warnings
  + CVE-2023-4582: Buffer Overflow in WebGL glGetProgramiv
  + CVE-2023-4583: Browsing Context potentially not cleared when closing Private Window
  + CVE-2023-4584: Memory safety bugs fixed in Firefox 117, Firefox ESR 102.15, Firefox ESR 115.2, Thunderbird 102.15, and Thunderbird 115.2
  + CVE-2023-4585: Memory safety bugs fixed in Firefox 117, Firefox ESR 115.2, and Thunderbird 115.2

* Thu Aug 17 2023 Alexey Gladkov <legion@altlinux.ru> 116.0.3-alt1
- New release (116.0.3).

* Tue Aug 01 2023 Alexey Gladkov <legion@altlinux.ru> 116.0-alt1
- New release (116.0).
- Sync desktop-file with fedora.
- Security fixes:
  + MFSA-RESERVE-2023-0001: Offscreen Canvas could have bypassed cross-origin restrictions
  + MFSA-RESERVE-2023-0002: Incorrect value used during WASM compilation
  + MFSA-RESERVE-2023-0003: Potential permissions request bypass via clickjacking
  + MFSA-RESERVE-2023-0004: Crash in DOMParser due to out-of-memory conditions
  + MFSA-RESERVE-2023-0005: Fix potential race conditions when releasing platform objects
  + MFSA-RESERVE-2023-0006: Stack buffer overflow in StorageManager
  + MFSA-RESERVE-2023-0007: Full screen notification obscured by file open dialog
  + MFSA-RESERVE-2023-0008: File deletion and privilege escalation through Firefox uninstaller
  + MFSA-RESERVE-2023-0009: Full screen notification obscured by external program
  + MFSA-RESERVE-2023-0010: Lack of warning when opening appref-ms files
  + MFSA-RESERVE-2023-0011: Cookie jar overflow caused unexpected cookie jar state
  + MFSA-RESERVE-2023-0012: Memory safety bugs fixed in Firefox 116, Firefox ESR 115.1, Firefox ESR 102.14, Thunderbird 115.1, and Thunderbird 102.14
  + MFSA-RESERVE-2023-0013: Memory safety bugs fixed in Firefox 116, Firefox ESR 115.1, and Thunderbird 115.1
  + MFSA-RESERVE-2023-0014: Memory safety bugs fixed in Firefox 116

* Mon Jul 31 2023 Alexey Gladkov <legion@altlinux.ru> 115.0.2-alt1
- New release (115.0.2).
- Security fixes:
  + CVE-2023-3600: Use-after-free in workers

* Tue Jul 04 2023 Alexey Gladkov <legion@altlinux.ru> 115.0-alt1
- New release (115.0).
- Security fixes:
  + CVE-2023-3482: Block all cookies bypass for localstorage
  + CVE-2023-37201: Use-after-free in WebRTC certificate generation
  + CVE-2023-37202: Potential use-after-free from compartment mismatch in SpiderMonkey
  + CVE-2023-37203: Drag and Drop API may provide access to local system files
  + CVE-2023-37204: Fullscreen notification obscured via option element
  + CVE-2023-37205: URL spoofing in address bar using RTL characters
  + CVE-2023-37206: Insufficient validation of symlinks in the FileSystem API
  + CVE-2023-37207: Fullscreen notification obscured
  + CVE-2023-37208: Lack of warning when opening Diagcab files
  + CVE-2023-37209: Use-after-free in `NotifyOnHistoryReload`
  + CVE-2023-37210: Full-screen mode exit prevention
  + CVE-2023-37211: Memory safety bugs fixed in Firefox 115, Firefox ESR 102.13, and Thunderbird 102.13
  + CVE-2023-37212: Memory safety bugs fixed in Firefox 115

* Thu Jun 15 2023 Alexey Gladkov <legion@altlinux.ru> 114.0.1-alt2
- Disabled libproxy support due to regressions.

* Sun Jun 11 2023 Alexey Gladkov <legion@altlinux.ru> 114.0.1-alt1
- New release (114.0.1).
- Security fixes:
  + CVE-2023-34414: Click-jacking certificate exceptions through rendering lag
  + CVE-2023-34415: Site-isolation bypass on sites that allow open redirects to data: urls
  + CVE-2023-34416: Memory safety bugs fixed in Firefox 114 and Firefox ESR 102.12
  + CVE-2023-34417: Memory safety bugs fixed in Firefox 114

* Tue May 09 2023 Alexey Gladkov <legion@altlinux.ru> 113.0-alt1
- New release (113.0).
- Security fixes:
  + CVE-2023-32205: Browser prompts could have been obscured by popups
  + CVE-2023-32206: Crash in RLBox Expat driver
  + CVE-2023-32207: Potential permissions request bypass via clickjacking
  + CVE-2023-32208: Leak of script base URL in service workers via import()
  + CVE-2023-32209: Persistent DoS via favicon image
  + CVE-2023-32210: Incorrect principal object ordering
  + CVE-2023-32211: Content process crash due to invalid wasm code
  + CVE-2023-32212: Potential spoof due to obscured address bar
  + CVE-2023-32213: Potential memory corruption in FileReader::DoReadData()
  + MFSA-TMP-2023-0002: Race condition in dav1d decoding
  + CVE-2023-32214: Potential DoS via exposed protocol handlers
  + CVE-2023-32215: Memory safety bugs fixed in Firefox 113 and Firefox ESR 102.11
  + CVE-2023-32216: Memory safety bugs fixed in Firefox 113

* Tue Apr 25 2023 Alexey Gladkov <legion@altlinux.ru> 112.0.2-alt1
- New release (112.0.2).

* Tue Apr 18 2023 Alexey Gladkov <legion@altlinux.ru> 112.0.1-alt1
- New release (112.0.1).

* Wed Apr 12 2023 Alexey Gladkov <legion@altlinux.ru> 112.0-alt1
- New release (112.0).
- Security fixes:
  + CVE-2023-29531: Out-of-bound memory access in WebGL on macOS
  + CVE-2023-29532: Mozilla Maintenance Service Write-lock bypass
  + CVE-2023-29533: Fullscreen notification obscured
  + CVE-2023-29534: Fullscreen notification could have been obscured on Firefox for Android
  + MFSA-TMP-2023-0001: Double-free in libwebp
  + CVE-2023-29535: Potential Memory Corruption following Garbage Collector compaction
  + CVE-2023-29536: Invalid free from JavaScript code
  + CVE-2023-29537: Data Races in font initialization code
  + CVE-2023-29538: Directory information could have been leaked to WebExtensions
  + CVE-2023-29539: Content-Disposition filename truncation leads to Reflected File Download
  + CVE-2023-29540: Iframe sandbox bypass using redirects and sourceMappingUrls
  + CVE-2023-29541: Files with malicious extensions could have been downloaded unsafely on Linux
  + CVE-2023-29542: Bypass of file download extension restrictions
  + CVE-2023-29543: Use-after-free in debugging APIs
  + CVE-2023-29544: Memory Corruption in garbage collector
  + CVE-2023-29545: Windows Save As dialog resolved environment variables
  + CVE-2023-29546: Screen recording in Private Browsing included address bar on Android
  + CVE-2023-29547: Secure document cookie could be spoofed with insecure cookie
  + CVE-2023-29548: Incorrect optimization result on ARM64
  + CVE-2023-29549: Javascript's bind function may have failed
  + CVE-2023-29550: Memory safety bugs fixed in Firefox 112 and Firefox ESR 102.10
  + CVE-2023-29551: Memory safety bugs fixed in Firefox 112

* Tue Mar 14 2023 Alexey Gladkov <legion@altlinux.ru> 111.0-alt1
- New release (111.0).
- Exclude arch i586.
- Security fixes:
  + CVE-2023-28159: Fullscreen Notification could have been hidden by download popups on Android
  + CVE-2023-25748: Fullscreen Notification could have been hidden by window prompts on Android
  + CVE-2023-25749: Firefox for Android may have opened third-party apps without a prompt
  + CVE-2023-25750: Potential ServiceWorker cache leak during private browsing mode
  + CVE-2023-25751: Incorrect code generation during JIT compilation
  + CVE-2023-28160: Redirect to Web Extension files may have leaked local path
  + CVE-2023-28164: URL being dragged from a removed cross-origin iframe into the same tab triggered navigation
  + CVE-2023-28161: One-time permissions granted to a local file were extended to other local files loaded in the same tab
  + CVE-2023-28162: Invalid downcast in Worklets
  + CVE-2023-25752: Potential out-of-bounds when accessing throttled streams
  + CVE-2023-28163: Windows Save As dialog resolved environment variables
  + CVE-2023-28176: Memory safety bugs fixed in Firefox 111 and Firefox ESR 102.9
  + CVE-2023-28177: Memory safety bugs fixed in Firefox 111

* Fri Mar 03 2023 Alexey Gladkov <legion@altlinux.ru> 110.0.1-alt1
- New release (110.0.1).

* Fri Feb 17 2023 Alexey Gladkov <legion@altlinux.ru> 110.0-alt1
- New release (110.0).
- Security fixes:
  + CVE-2023-25728: Content security policy leak in violation reports using iframes
  + CVE-2023-25730: Screen hijack via browser fullscreen mode
  + CVE-2023-25743: Fullscreen notification not shown in Firefox Focus
  + CVE-2023-0767: Arbitrary memory write via PKCS 12 in NSS
  + CVE-2023-25735: Potential use-after-free from compartment mismatch in SpiderMonkey
  + CVE-2023-25737: Invalid downcast in SVGUtils::SetupStrokeGeometry
  + CVE-2023-25738: Printing on Windows could potentially crash Firefox with some device drivers
  + CVE-2023-25739: Use-after-free in mozilla::dom::ScriptLoadContext::~ScriptLoadContext
  + CVE-2023-25729: Extensions could have opened external schemes without user knowledge
  + CVE-2023-25732: Out of bounds memory write from EncodeInputStream
  + CVE-2023-25734: Opening local .url files could cause unexpected network loads
  + CVE-2023-25740: Opening local .scf files could cause unexpected network loads
  + CVE-2023-25731: Prototype pollution when rendering URLPreview
  + CVE-2023-25733: Possible null pointer dereference in TaskbarPreviewCallback
  + CVE-2023-25736: Invalid downcast in GetTableSelectionMode
  + CVE-2023-25741: Same-origin policy leak via image drag and drop
  + CVE-2023-25742: Web Crypto ImportKey crashes tab
  + CVE-2023-25744: Memory safety bugs fixed in Firefox 110 and Firefox ESR 102.8
  + CVE-2023-25745: Memory safety bugs fixed in Firefox 110

* Wed Feb 01 2023 Alexey Gladkov <legion@altlinux.ru> 109.0.1-alt1
- New release (109.0.1).

* Wed Jan 18 2023 Alexey Gladkov <legion@altlinux.ru> 109.0-alt1
- New release (109.0).
- Security fixes:
  + CVE-2023-23597: Logic bug in process allocation allowed to read arbitrary files
  + CVE-2023-23598: Arbitrary file read from GTK drag and drop on Linux
  + CVE-2023-23599: Malicious command could be hidden in devtools output on Windows
  + CVE-2023-23600: Notification permissions persisted between Normal and Private Browsing on Android
  + CVE-2023-23601: URL being dragged from cross-origin iframe into same tab triggers navigation
  + CVE-2023-23602: Content Security Policy wasn't being correctly applied to WebSockets in WebWorkers
  + CVE-2023-23603: Calls to <code>console.log</code> allowed bypasing Content Security Policy via format directive
  + CVE-2023-23604: Creation of duplicate <code>SystemPrincipal</code> from less secure contexts
  + CVE-2023-23605: Memory safety bugs fixed in Firefox 109 and Firefox ESR 102.7
  + CVE-2023-23606: Memory safety bugs fixed in Firefox 109

* Mon Dec 19 2022 Alexey Gladkov <legion@altlinux.ru> 108.0.1-alt1
- New release (108.0.1).

* Wed Dec 14 2022 Alexey Gladkov <legion@altlinux.ru> 108.0-alt1
- New release (108.0).
- Security fixes:
  + CVE-2022-46871: libusrsctp library out of date
  + CVE-2022-46872: Arbitrary file read from a compromised content process
  + CVE-2022-46873: Firefox did not implement the CSP directive unsafe-hashes
  + CVE-2022-46874: Drag and Dropped Filenames could have been truncated to malicious extensions
  + CVE-2022-46875: Download Protections were bypassed by .atloc and .ftploc files on Mac OS
  + CVE-2022-46877: Fullscreen notification bypass
  + CVE-2022-46878: Memory safety bugs fixed in Firefox 108 and Firefox ESR 102.6
  + CVE-2022-46879: Memory safety bugs fixed in Firefox 108

* Sat Dec 10 2022 Alexey Gladkov <legion@altlinux.ru> 107.0.1-alt2
- glxtest: Add patch to delay terminating the EGLDisplay.

* Fri Dec 02 2022 Alexey Gladkov <legion@altlinux.ru> 107.0.1-alt1
- New release (107.0.1).

* Tue Nov 15 2022 Alexey Gladkov <legion@altlinux.ru> 107.0-alt1
- New release (107.0).
- Security fixes:
  + CVE-2022-45403: Service Workers might have learned size of cross-origin media files
  + CVE-2022-45404: Fullscreen notification bypass
  + CVE-2022-45405: Use-after-free in InputStream implementation
  + CVE-2022-45406: Use-after-free of a JavaScript Realm
  + CVE-2022-45407: Loading fonts on workers was not thread-safe
  + CVE-2022-45408: Fullscreen notification bypass via windowName
  + CVE-2022-45409: Use-after-free in Garbage Collection
  + CVE-2022-45410: ServiceWorker-intercepted requests bypassed SameSite cookie policy
  + CVE-2022-45411: Cross-Site Tracing was possible via non-standard override headers
  + CVE-2022-45412: Symlinks may resolve to partially uninitialized buffers
  + CVE-2022-45413: SameSite=Strict cookies could have been sent cross-site via intent URLs
  + CVE-2022-40674: Use-after-free vulnerability in expat
  + CVE-2022-45415: Downloaded file may have been saved with malicious extension
  + CVE-2022-45416: Keystroke Side-Channel Leakage
  + CVE-2022-45417: Service Workers in Private Browsing Mode may have been written to disk
  + CVE-2022-45418: Custom mouse cursor could have been drawn over browser UiI
  + CVE-2022-45419: Deleting a security exception did not take effect immediately
  + CVE-2022-45420: Iframe contents could be rendered outside the iframe
  + CVE-2022-45421: Memory safety bugs fixed in Firefox 107 and Firefox ESR 102.5

* Sat Nov 05 2022 Alexey Gladkov <legion@altlinux.ru> 106.0.5-alt1
- New release (106.0.5).

* Thu Oct 27 2022 Alexey Gladkov <legion@altlinux.ru> 106.0.2-alt1
- New release (106.0.2).

* Fri Oct 21 2022 Alexey Gladkov <legion@altlinux.ru> 106.0.1-alt1
- New release (106.0.1).

* Tue Oct 18 2022 Alexey Gladkov <legion@altlinux.ru> 106.0-alt1
- New release (106.0).
- Security fixes:
  + CVE-2022-42927: Same-origin policy violation could have leaked cross-origin URLs
  + CVE-2022-42928: Memory Corruption in JS Engine
  + CVE-2022-42929: Denial of Service via window.print
  + CVE-2022-42930: Race condition in DOM Workers
  + CVE-2022-42931: Username saved to a plaintext file on disk
  + CVE-2022-42932: Memory safety bugs fixed in Firefox 106 and Firefox ESR 102.4

* Sat Oct 08 2022 Alexey Gladkov <legion@altlinux.ru> 105.0.3-alt1
- New release (105.0.3).

* Thu Oct 06 2022 Alexey Gladkov <legion@altlinux.ru> 105.0.2-alt1
- New release (105.0.2).

* Fri Sep 23 2022 Alexey Gladkov <legion@altlinux.ru> 105.0.1-alt1
- New release (105.0.1).

* Wed Sep 21 2022 Alexey Gladkov <legion@altlinux.ru> 105.0-alt1
- New release (105.0).
- Security fixes:
  + CVE-2022-40959: Bypassing FeaturePolicy restrictions on transient pages
  + CVE-2022-40960: Data-race when parsing non-UTF-8 URLs in threads
  + CVE-2022-40958: Bypassing Secure Context restriction for cookies with __Host and __Secure prefix
  + CVE-2022-40961: Stack-buffer overflow when initializing Graphics
  + CVE-2022-40956: Content-Security-Policy base-uri bypass
  + CVE-2022-40957: Incoherent instruction cache when building WASM on ARM64
  + CVE-2022-40962: Memory safety bugs fixed in Firefox 105 and Firefox ESR 102.3

* Thu Sep 08 2022 Alexey Gladkov <legion@altlinux.ru> 104.0.2-alt2
- Merge firefox-wayland to firefox (ALT#43733).
- Drop gtk2 support.

* Wed Sep 07 2022 Alexey Gladkov <legion@altlinux.ru> 104.0.2-alt1
- New release (104.0.2).
- Use LLVM 14.

* Wed Aug 31 2022 Alexey Gladkov <legion@altlinux.ru> 104.0.1-alt1
- New release (104.0.1).

* Tue Aug 16 2022 Alexey Gladkov <legion@altlinux.ru> 104.0-alt1
- New release (104.0).
- Security fixes:
  + CVE-2022-38472: Address bar spoofing via XSLT error handling
  + CVE-2022-38473: Cross-origin XSLT Documents would have inherited the parent's permissions
  + CVE-2022-38474: Recording notification not shown when microphone was recording on Android
  + CVE-2022-38475: Attacker could write a value to a zero-length array
  + CVE-2022-38477: Memory safety bugs fixed in Firefox 104 and Firefox ESR 102.2
  + CVE-2022-38478: Memory safety bugs fixed in Firefox 104, Firefox ESR 102.2, and Firefox ESR 91.13

* Mon Aug 01 2022 Alexey Gladkov <legion@altlinux.ru> 103.0.1-alt1
- New release (103.0.1).

* Tue Jul 26 2022 Alexey Gladkov <legion@altlinux.ru> 103.0-alt1
- New release (103.0).
- Security fixes:
  + CVE-2022-36319: Mouse Position spoofing with CSS transforms
  + CVE-2022-36317: Long URL would hang Firefox for Android
  + CVE-2022-36318: Directory indexes for bundled resources reflected URL parameters
  + CVE-2022-36314: Opening local <code>.lnk</code> files could cause unexpected network loads
  + CVE-2022-36315: Preload Cache Bypasses Subresource Integrity
  + CVE-2022-36316: Performance API leaked whether a cross-site resource is redirecting
  + CVE-2022-36320: Memory safety bugs fixed in Firefox 103
  + CVE-2022-2505: Memory safety bugs fixed in Firefox 103 and 102.1

* Wed Jun 29 2022 Alexey Gladkov <legion@altlinux.ru> 102.0-alt1
- New release (102.0).
- Use internal libevent.
- Security fixes:
  + CVE-2022-34479: A popup window could be resized in a way to overlay the address bar with web content
  + CVE-2022-34470: Use-after-free in nsSHistory
  + CVE-2022-34468: CSP sandbox header without `allow-scripts` can be bypassed via retargeted javascript: URI
  + CVE-2022-34482: Drag and drop of malicious image could have led to malicious executable and potential code execution
  + CVE-2022-34483: Drag and drop of malicious image could have led to malicious executable and potential code execution
  + CVE-2022-34476: ASN.1 parser could have been tricked into accepting malformed ASN.1
  + CVE-2022-34481: Potential integer overflow in ReplaceElementsAt
  + CVE-2022-34474: Sandboxed iframes could redirect to external schemes
  + CVE-2022-34469: TLS certificate errors on HSTS-protected domains could be bypassed by the user on Firefox for Android
  + CVE-2022-34471: Compromised server could trick a browser into an addon downgrade
  + CVE-2022-34472: Unavailable PAC file resulted in OCSP requests being blocked
  + CVE-2022-34478: Microsoft protocols can be attacked if a user accepts a prompt
  + CVE-2022-2200: Undesired attributes could be set as part of prototype pollution
  + CVE-2022-34480: Free of uninitialized pointer in lg_init
  + CVE-2022-34477: MediaError message property leaked information on cross-origin same-site pages
  + CVE-2022-34475: HTML Sanitizer could have been bypassed via same-origin script via use tags
  + CVE-2022-34473: HTML Sanitizer could have been bypassed via use tags
  + CVE-2022-34484: Memory safety bugs fixed in Firefox 102 and Firefox ESR 91.11
  + CVE-2022-34485: Memory safety bugs fixed in Firefox 102

* Fri Jun 10 2022 Alexey Gladkov <legion@altlinux.ru> 101.0.1-alt1
- New release (101.0.1).

* Thu Jun 02 2022 Alexey Gladkov <legion@altlinux.ru> 101.0-alt2
- Wayland: Add fix for utility popups (MOZ#1771104).
- Use LLVM12 again.

* Wed Jun 01 2022 Alexey Gladkov <legion@altlinux.ru> 101.0-alt1
- New release (101.0).
- Use internal cbindgen again.
- Security fixes:
  + CVE-2022-31736: Cross-Origin resource's length leaked
  + CVE-2022-31737: Heap buffer overflow in WebGL
  + CVE-2022-31738: Browser window spoof using fullscreen mode
  + CVE-2022-31739: Attacker-influenced path traversal when saving downloaded files
  + CVE-2022-31740: Register allocation problem in WASM on arm64
  + CVE-2022-31741: Uninitialized variable leads to invalid memory read
  + CVE-2022-31742: Querying a WebAuthn token with a large number of allowCredential entries may have leaked cross-origin information
  + CVE-2022-31743: HTML Parsing incorrectly ended HTML comments prematurely
  + CVE-2022-31744: CSP bypass enabling stylesheet injection
  + CVE-2022-31745: Incorrect Assertion caused by unoptimized array shift operations
  + CVE-2022-1919: Memory Corruption when manipulating webp images
  + CVE-2022-31747: Memory safety bugs fixed in Firefox 101 and Firefox ESR 91.10
  + CVE-2022-31748: Memory safety bugs fixed in Firefox 101

* Sat May 21 2022 Alexey Gladkov <legion@altlinux.ru> 100.0.2-alt1
- New release (100.0.2).
- Security fixes:
  + CVE-2022-1802: Prototype pollution in Top-Level Await implementation
  + CVE-2022-1529: Untrusted input used in JavaScript object indexing, leading to prototype pollution

* Tue May 03 2022 Alexey Gladkov <legion@altlinux.ru> 100.0-alt1
- New release (100.0).
- Security fixes:
  + CVE-2022-29914: Fullscreen notification bypass using popups
  + CVE-2022-29909: Bypassing permission prompt in nested browsing contexts
  + CVE-2022-29916: Leaking browser history with CSS variables
  + CVE-2022-29911: iframe Sandbox bypass
  + CVE-2022-29912: Reader mode bypassed SameSite cookies
  + CVE-2022-29910: Firefox for Android forgot HTTP Strict Transport Security settings
  + CVE-2022-29915: Leaking cross-origin redirect through the Performance API
  + CVE-2022-29917: Memory safety bugs fixed in Firefox 100 and Firefox ESR 91.9
  + CVE-2022-29918: Memory safety bugs fixed in Firefox 100

* Fri Apr 15 2022 Alexey Gladkov <legion@altlinux.ru> 99.0.1-alt1
- New release (99.0.1).

* Tue Apr 05 2022 Alexey Gladkov <legion@altlinux.ru> 99.0-alt1
- New release (99.0).
- Stop shipping user-installed search plugins (MOZ#1643679, MOZ#1203167).
- Exclude arch ppc64le.
- Security fixes:
  + CVE-2022-1097: Use-after-free in NSSToken objects
  + CVE-2022-28281: Out of bounds write due to unexpected WebAuthN Extensions
  + CVE-2022-28282: Use-after-free in DocumentL10n::TranslateDocument
  + CVE-2022-28283: Missing security checks for fetching sourceMapURL
  + CVE-2022-28284: Script could be executed via svg's use element
  + CVE-2022-28285: Incorrect AliasSet used in JIT Codegen
  + CVE-2022-28286: iframe contents could be rendered outside the border
  + CVE-2022-28287: Text Selection could crash Firefox
  + CVE-2022-24713: Denial of Service via complex regular expressions
  + CVE-2022-28289: Memory safety bugs fixed in Firefox 99 and Firefox ESR 91.8
  + CVE-2022-28288: Memory safety bugs fixed in Firefox 99

* Thu Mar 24 2022 Alexey Gladkov <legion@altlinux.ru> 98.0.2-alt1
- New release (98.0.2).

* Thu Mar 17 2022 Alexey Gladkov <legion@altlinux.ru> 98.0.1-alt1
- New release (98.0.1).
- Update localization.
- Prevented exclusion some of Russian extensions and bookmarks.

* Tue Mar 08 2022 Alexey Gladkov <legion@altlinux.ru> 98.0-alt1
- New release (98.0).
- Security fixes:
  + CVE-2022-26383: Browser window spoof using fullscreen mode
  + CVE-2022-26384: iframe allow-scripts sandbox bypass
  + CVE-2022-26387: Time-of-check time-of-use bug when verifying add-on signatures
  + CVE-2022-26381: Use-after-free in text reflows
  + CVE-2022-26382: Autofill Text could be exfiltrated via side-channel attacks
  + CVE-2022-26385: Use-after-free in thread shutdown
  + CVE-2022-0843: Memory safety bugs fixed in Firefox 98

* Sun Mar 06 2022 Alexey Gladkov <legion@altlinux.ru> 97.0.2-alt1
- New release (97.0.2).
- Security fixes:
  + CVE-2022-26485: Use-after-free in XSLT parameter processing
  + CVE-2022-26486: Use-after-free in WebGPU IPC Framework

* Fri Feb 18 2022 Alexey Gladkov <legion@altlinux.ru> 97.0.1-alt1
- New release (97.0.1).

* Wed Feb 09 2022 Alexey Gladkov <legion@altlinux.ru> 97.0-alt1
- New release (97.0).
- Security fixes:
  + CVE-2022-22753: Privilege Escalation to SYSTEM on Windows via Maintenance Service
  + CVE-2022-22754: Extensions could have bypassed permission confirmation during update
  + CVE-2022-22755: XSL could have allowed JavaScript execution after a tab was closed
  + CVE-2022-22756: Drag and dropping an image could have resulted in the dropped object being an executable
  + CVE-2022-22757: Remote Agent did not prevent local websites from connecting
  + CVE-2022-22758: tel: links could have sent USSD codes to the dialer on Firefox for Android
  + CVE-2022-22759: Sandboxed iframes could have executed script if the parent appended elements
  + CVE-2022-22760: Cross-Origin responses could be distinguished between script and non-script content-types
  + CVE-2022-22761: frame-ancestors Content Security Policy directive was not enforced for framed extension pages
  + CVE-2022-22762: JavaScript Dialogs could have been displayed over other domains on Firefox for Android
  + CVE-2022-22764: Memory safety bugs fixed in Firefox 97 and Firefox ESR 91.6
  + CVE-2022-0511: Memory safety bugs fixed in Firefox 97

* Tue Feb 01 2022 Alexey Gladkov <legion@altlinux.ru> 96.0.3-alt1
- New release (96.0.3).
- Enable debuginfo on 64-bit architectures.
- Privacy config:
  + Disable merino service.
  + Disable more suggests in the urlbar.

* Fri Jan 21 2022 Alexey Gladkov <legion@altlinux.ru> 96.0.2-alt2
- Add forgotten source code updates.

* Thu Jan 20 2022 Alexey Gladkov <legion@altlinux.ru> 96.0.2-alt1
- New release (96.0.2).

* Sat Jan 15 2022 Alexey Gladkov <legion@altlinux.ru> 96.0.1-alt1
- New release (96.0.1).

* Wed Jan 12 2022 Alexey Gladkov <legion@altlinux.ru> 96.0-alt1
- New release (96.0).
- Disable webrtc for armh, ppc64le.
- Security fixes:
  + CVE-2022-22746: Calling into reportValidity could have lead to fullscreen window spoof
  + CVE-2022-22743: Browser window spoof using fullscreen mode
  + CVE-2022-22742: Out-of-bounds memory access when inserting text in edit mode
  + CVE-2022-22741: Browser window spoof using fullscreen mode
  + CVE-2022-22740: Use-after-free of ChannelEventQueue::mOwner
  + CVE-2022-22738: Heap-buffer-overflow in blendGaussianBlur
  + CVE-2022-22737: Race condition when playing audio files
  + CVE-2021-4140: Iframe sandbox bypass with XSLT
  + CVE-2022-22750: IPC passing of resource handles could have lead to sandbox bypass
  + CVE-2022-22749: Lack of URL restrictions when scanning QR codes
  + CVE-2022-22748: Spoofed origin on external protocol launch dialog
  + CVE-2022-22745: Leaking cross-origin URLs through securitypolicyviolation event
  + CVE-2022-22744: The 'Copy as curl' feature in DevTools did not fully escape website-controlled data, potentially leading to command injection
  + CVE-2022-22747: Crash when handling empty pkcs7 sequence
  + CVE-2022-22736: Potential local privilege escalation when loading modules from the install directory.
  + CVE-2022-22739: Missing throttling on external protocol launch dialog
  + CVE-2022-22751: Memory safety bugs fixed in Firefox 96 and Firefox ESR 91.5
  + CVE-2022-22752: Memory safety bugs fixed in Firefox 96

* Fri Dec 17 2021 Alexey Gladkov <legion@altlinux.ru> 95.0.1-alt1
- New release (95.0.1).

* Wed Dec 08 2021 Alexey Gladkov <legion@altlinux.ru> 95.0-alt1
- New release (95.0).
- Security fixes:
  + CVE-2021-43536: URL leakage when navigating while executing asynchronous function
  + CVE-2021-43537: Heap buffer overflow when using structured clone
  + CVE-2021-43538: Missing fullscreen and pointer lock notification when requesting both
  + CVE-2021-43539: GC rooting failure when calling wasm instance methods
  + MOZ-2021-0010: Use-after-free in fullscreen objects on MacOS
  + CVE-2021-43540: WebExtensions could have installed persistent ServiceWorkers
  + CVE-2021-43541: External protocol handler parameters were unescaped
  + CVE-2021-43542: XMLHttpRequest error codes could have leaked the existence of an external protocol handler
  + CVE-2021-43543: Bypass of CSP sandbox directive when embedding
  + CVE-2021-43544: Receiving a malicious URL as text through a SEND intent could have led to XSS
  + CVE-2021-43545: Denial of Service when using the Location API in a loop
  + CVE-2021-43546: Cursor spoofing could overlay user interface when native cursor is zoomed
  + MOZ-2021-0009: Memory safety bugs fixed in Firefox 95 and Firefox ESR 91.4

* Fri Nov 19 2021 Alexey Gladkov <legion@altlinux.ru> 94.0.2-alt1
- New release (94.0.2).

* Tue Nov 02 2021 Alexey Gladkov <legion@altlinux.ru> 94.0-alt1
- New release (94.0).
- Security fixes:
  + CVE-2021-38503: iframe sandbox rules did not apply to XSLT stylesheets
  + CVE-2021-38504: Use-after-free in file picker dialog
  + CVE-2021-38505: Windows 10 Cloud Clipboard may have recorded sensitive user data
  + CVE-2021-38506: Firefox could be coaxed into going into fullscreen mode without notification or warning
  + CVE-2021-38507: Opportunistic Encryption in HTTP2 could be used to bypass the Same-Origin-Policy on services hosted on other ports
  + MOZ-2021-0003: Universal XSS in Firefox for Android via QR Code URLs
  + CVE-2021-38508: Permission Prompt could be overlaid, resulting in user confusion and potential spoofing
  + MOZ-2021-0004: Web Extensions could access pre-redirect URL when their context menu was triggered by a user
  + CVE-2021-38509: Javascript alert box could have been spoofed onto an arbitrary domain
  + CVE-2021-38510: Download Protections were bypassed by .inetloc files on Mac OS
  + MOZ-2021-0005: 'Copy Image Link' context menu action could have been abused to see authentication tokens
  + MOZ-2021-0006: URL Parsing may incorrectly parse internationalized domains
  + MOZ-2021-0007: Memory safety bugs fixed in Firefox 94 and Firefox ESR 91.3

* Wed Oct 06 2021 Alexey Gladkov <legion@altlinux.ru> 93.0-alt1
- New release (93.0).
- Security fixes:
  + CVE-2021-38496: Use-after-free in MessageTask
  + CVE-2021-38497: Validation message could have been overlaid on another origin
  + CVE-2021-38498: Use-after-free of nsLanguageAtomService object
  + CVE-2021-32810: Data race in crossbeam-deque
  + CVE-2021-38500: Memory safety bugs fixed in Firefox 93, Firefox ESR 78.15, and Firefox ESR 91.2
  + CVE-2021-38501: Memory safety bugs fixed in Firefox 93 and Firefox ESR 91.2
  + CVE-2021-38499: Memory safety bugs fixed in Firefox 93

* Tue Sep 28 2021 Alexey Gladkov <legion@altlinux.ru> 92.0.1-alt1
- New release (92.0.1).

* Tue Sep 07 2021 Alexey Gladkov <legion@altlinux.ru> 92.0-alt1
- New release (92.0).
- Security fixes:
  + CVE-2021-29993: Handling custom intents could lead to crashes and UI spoofs
  + CVE-2021-38491: Mixed-Content-Blocking was unable to check opaque origins
  + CVE-2021-38492: Navigating to `mk:` URL scheme could load Internet Explorer
  + CVE-2021-38493: Memory safety bugs fixed in Firefox 92, Firefox ESR 78.14 and Firefox ESR 91.1
  + CVE-2021-38494: Memory safety bugs fixed in Firefox 92

* Tue Sep 07 2021 Alexey Gladkov <legion@altlinux.ru> 91.0.2-alt2
- Rebuild with llvm12.0.

* Wed Aug 25 2021 Alexey Gladkov <legion@altlinux.ru> 91.0.2-alt1
- New release (91.0.2).

* Wed Aug 18 2021 Alexey Gladkov <legion@altlinux.ru> 91.0.1-alt1
- New release (91.0.1).
- Security fixes:
  + CVE-2021-29991: Header Splitting possible with HTTP/3 Responses

* Tue Aug 10 2021 Alexey Gladkov <legion@altlinux.ru> 91.0-alt1
- New release (91.0).
- Security fixes:
  + CVE-2021-29986: Race condition when resolving DNS names could have led to memory corruption
  + CVE-2021-29981: Live range splitting could have led to conflicting assignments in the JIT
  + CVE-2021-29988: Memory corruption as a result of incorrect style treatment
  + CVE-2021-29983: Firefox for Android could get stuck in fullscreen mode
  + CVE-2021-29984: Incorrect instruction reordering during JIT optimization
  + CVE-2021-29980: Uninitialized memory in a canvas object could have led to memory corruption
  + CVE-2021-29987: Users could have been tricked into accepting unwanted permissions on Linux
  + CVE-2021-29985: Use-after-free media channels
  + CVE-2021-29982: Single bit data leak due to incorrect JIT optimization and type confusion
  + CVE-2021-29989: Memory safety bugs fixed in Firefox 91 and Firefox ESR 78.13
  + CVE-2021-29990: Memory safety bugs fixed in Firefox 91

* Fri Jul 23 2021 Alexey Gladkov <legion@altlinux.ru> 90.0.2-alt1
- New release (90.0.2).

* Tue Jul 20 2021 Alexey Gladkov <legion@altlinux.ru> 90.0.1-alt1
- New release (90.0.1).

* Tue Jul 13 2021 Alexey Gladkov <legion@altlinux.ru> 90.0-alt1
- New release (90.0).
- Move rpm-build-firefox from firefox to separate package.
- Security fixes:
  + CVE-2021-29970: Use-after-free in accessibility features of a document
  + CVE-2021-29971: Granted permissions only compared host; omitting scheme and port on Android
  + CVE-2021-30547: Out of bounds write in ANGLE
  + CVE-2021-29972: Use of out-of-date library included use-after-free vulnerability
  + CVE-2021-29973: Password autofill on HTTP websites was enabled without user interaction on Android
  + CVE-2021-29974: HSTS errors could be overridden when network partitioning was enabled
  + CVE-2021-29975: Text message could be overlaid on top of another website
  + CVE-2021-29976: Memory safety bugs fixed in Firefox 90 and Firefox ESR 78.12
  + CVE-2021-29977: Memory safety bugs fixed in Firefox 90

* Fri Jul 09 2021 Alexey Gladkov <legion@altlinux.ru> 89.0.2-alt2
- Enable searching system- and account-global directories for extensions (ALT#40364).

* Tue Jun 29 2021 Alexey Gladkov <legion@altlinux.ru> 89.0.2-alt1
- New release (89.0.2).

* Thu Jun 17 2021 Alexey Gladkov <legion@altlinux.ru> 89.0.1-alt1
- New release (89.0.1).
- Security fixes:
  + CVE-2021-29968: Out of bounds read when drawing text characters onto a Canvas

* Thu Jun 03 2021 Alexey Gladkov <legion@altlinux.ru> 89.0-alt1
- New release (89.0).
- Security fixes:
  + CVE-2021-29965: Password Manager on Firefox for Android susceptible to domain spoofing
  + CVE-2021-29960: Filenames printed from private browsing mode incorrectly retained in preferences
  + CVE-2021-29961: Firefox UI spoof using `<select>` elements and CSS scaling
  + CVE-2021-29963: Shared cookies for search suggestions in private browsing mode
  + CVE-2021-29964: Out of bounds-read when parsing a `WM_COPYDATA` message
  + CVE-2021-29959: Devices could be re-enabled without additional permission prompt
  + CVE-2021-29962: No rate-limiting for popups on Firefox for Android
  + CVE-2021-29967: Memory safety bugs fixed in Firefox 89 and Firefox ESR 78.11
  + CVE-2021-29966: Memory safety bugs fixed in Firefox 89

* Fri May 07 2021 Alexey Gladkov <legion@altlinux.ru> 88.0.1-alt1
- New release (88.0.1).
- Security fixes:
  + CVE-2021-29953: Universal Cross-Site Scripting
  + CVE-2021-29952: Race condition in Web Render Components

* Mon Apr 19 2021 Alexey Gladkov <legion@altlinux.ru> 88.0-alt1
- New release (88.0).
- Security fixes:
  + CVE-2021-23994: Out of bound write due to lazy initialization
  + CVE-2021-23995: Use-after-free in Responsive Design Mode
  + CVE-2021-23996: Content rendered outside of webpage viewport
  + CVE-2021-23997: Use-after-free when freeing fonts from cache
  + CVE-2021-23998: Secure Lock icon could have been spoofed
  + CVE-2021-23999: Blob URLs may have been granted additional privileges
  + CVE-2021-24000: requestPointerLock() could be applied to a tab different from the visible tab
  + CVE-2021-24001: Testing code could have enabled session history manipulations by a compromised content process
  + CVE-2021-24002: Arbitrary FTP command execution on FTP servers using an encoded URL
  + CVE-2021-29945: Incorrect size computation in WebAssembly JIT could lead to null-reads
  + CVE-2021-29944: HTML injection vulnerability in Firefox for Android's Reader View
  + CVE-2021-29946: Port blocking could be bypassed
  + CVE-2021-29947: Memory safety bugs fixed in Firefox 88

* Wed Mar 24 2021 Alexey Gladkov <legion@altlinux.ru> 87.0-alt1
- New release (87.0).
- Security fixes:
  + CVE-2021-23981: Texture upload into an unbound backing buffer resulted in an out-of-bound read
  + CVE-2021-23982: Internal network hosts could have been probed by a malicious webpage
  + CVE-2021-23983: Transitions for invalid ::marker properties resulted in memory corruption
  + CVE-2021-23984: Malicious extensions could have spoofed popup information
  + CVE-2021-23985: Devtools remote debugging feature could have been enabled without indication to the user
  + CVE-2021-23986: A malicious extension could have performed credential-less same origin policy violations
  + CVE-2021-23987: Memory safety bugs fixed in Firefox 87 and Firefox ESR 78.9
  + CVE-2021-23988: Memory safety bugs fixed in Firefox 87

* Mon Mar 01 2021 Alexey Gladkov <legion@altlinux.ru> 86.0-alt1
- New release (86.0).
- Security fixes:
  + CVE-2021-23969: Content Security Policy violation report could have contained the destination of a redirect
  + CVE-2021-23970: Multithreaded WASM triggered assertions validating separation of script domains
  + CVE-2021-23968: Content Security Policy violation report could have contained the destination of a redirect
  + CVE-2021-23974: noscript elements could have led to an HTML Sanitizer bypass
  + CVE-2021-23971: A website's Referrer-Policy could have been be overridden, potentially resulting in the full URL being sent as a Referrer
  + CVE-2021-23976: Local spoofing of web manifests for arbitrary pages in Firefox for Android
  + CVE-2021-23977: Malicious application could read sensitive data from Firefox for Android's application directories
  + CVE-2021-23972: HTTP Auth phishing warning was omitted when a redirect is cached
  + CVE-2021-23975: about:memory Measure function caused an incorrect pointer operation
  + CVE-2021-23973: MediaError message property could have leaked information about cross-origin resources
  + CVE-2021-23978: Memory safety bugs fixed in Firefox 86 and Firefox ESR 78.8
  + CVE-2021-23979: Memory safety bugs fixed in Firefox 86

* Tue Feb 09 2021 Alexey Gladkov <legion@altlinux.ru> 85.0.2-alt1
- New release (85.0.2).

* Fri Feb 05 2021 Alexey Gladkov <legion@altlinux.ru> 85.0.1-alt1
- New release (85.0.1).
- Security fixes:
  + MOZ-2021-0001: Buffer overflow in depth pitch calculations for compressed textures

* Tue Jan 26 2021 Alexey Gladkov <legion@altlinux.ru> 85.0-alt1
- New release (85.0).
- Security fixes:
  + CVE-2021-23953: Cross-origin information leakage via redirected PDF requests
  + CVE-2021-23954: Type confusion when using logical assignment operators in JavaScript switch statements
  + CVE-2021-23955: Clickjacking across tabs through misusing requestPointerLock
  + CVE-2021-23956: File picker dialog could have been used to disclose a complete directory
  + CVE-2021-23957: Iframe sandbox could have been bypassed on Android via the intent URL scheme
  + CVE-2021-23958: Screen sharing permission leaked across tabs
  + CVE-2021-23959: Cross-Site Scripting in error pages on Firefox for Android
  + CVE-2021-23960: Use-after-poison for incorrectly redeclared JavaScript variables during GC
  + CVE-2021-23961: More internal network hosts could have been probed by a malicious webpage
  + CVE-2021-23962: Use-after-poison in <code>nsTreeBodyFrame::RowCountChanged</code>
  + CVE-2021-23963: Permission prompt inaccessible after asking for additional permissions
  + CVE-2021-23964: Memory safety bugs fixed in Firefox 85 and Firefox ESR 78.7
  + CVE-2021-23965: Memory safety bugs fixed in Firefox 85

* Wed Jan 06 2021 Alexey Gladkov <legion@altlinux.ru> 84.0.2-alt1
- New release (84.0.2).
- Security fixes:
  + CVE-2020-16044: Use-after-free write when handling a malicious COOKIE-ECHO SCTP chunk
- Add firefox GNOME Shell search provider.
- Enable smooth scrolling option.

* Sat Dec 26 2020 Alexey Gladkov <legion@altlinux.ru> 84.0.1-alt1
- New release (84.0.1).
- No longer requires autoconf_2.13 to build.

* Thu Dec 17 2020 Alexey Gladkov <legion@altlinux.ru> 84.0-alt1
- New release (84.0).
- Security fixes:
  + CVE-2020-16042: Operations on a BigInt could have caused uninitialized memory to be exposed
  + CVE-2020-26971: Heap buffer overflow in WebGL
  + CVE-2020-26972: Use-After-Free in WebGL
  + CVE-2020-26973: CSS Sanitizer performed incorrect sanitization
  + CVE-2020-26974: Incorrect cast of StyleGenericFlexBasis resulted in a heap use-after-free
  + CVE-2020-26975: Malicious applications on Android could have induced Firefox for Android into sending arbitrary attacker-specified headers
  + CVE-2020-26976: HTTPS pages could have been intercepted by a registered service worker when they should not have been
  + CVE-2020-26977: URL spoofing via unresponsive port in Firefox for Android
  + CVE-2020-26978: Internal network hosts could have been probed by a malicious webpage
  + CVE-2020-26979: When entering an address in the address or search bars, a website could have redirected the user before they were navigated to the intended url
  + CVE-2020-35111: The proxy.onRequest API did not catch view-source URLs
  + CVE-2020-35112: Opening an extension-less download may have inadvertently launched an executable instead
  + CVE-2020-35113: Memory safety bugs fixed in Firefox 84 and Firefox ESR 78.6
  + CVE-2020-35114: Memory safety bugs fixed in Firefox 84

* Wed Nov 25 2020 Alexey Gladkov <legion@altlinux.ru> 83.0-alt2
- Fix alternatives.

* Tue Nov 17 2020 Alexey Gladkov <legion@altlinux.ru> 83.0-alt1
- New release (83.0).
- Security fixes:
  + CVE-2020-26951: Parsing mismatches could confuse and bypass security sanitizer for chrome privileged code
  + CVE-2020-26952: Out of memory handling of JITed, inlined functions could lead to a memory corruption
  + CVE-2020-16012: Variable time processing of cross-origin images during drawImage calls
  + CVE-2020-26953: Fullscreen could be enabled without displaying the security UI
  + CVE-2020-26954: Local spoofing of web manifests for arbitrary pages in Firefox for Android
  + CVE-2020-26955: Cookies set during file downloads are shared between normal and Private Browsing Mode in Firefox for Android
  + CVE-2020-26956: XSS through paste (manual and clipboard API)
  + CVE-2020-26957: OneCRL was not working in Firefox for Android
  + CVE-2020-26958: Requests intercepted through ServiceWorkers lacked MIME type restrictions
  + CVE-2020-26959: Use-after-free in WebRequestService
  + CVE-2020-26960: Potential use-after-free in uses of nsTArray
  + CVE-2020-15999: Heap buffer overflow in freetype
  + CVE-2020-26961: DoH did not filter IPv4 mapped IP Addresses
  + CVE-2020-26962: Cross-origin iframes supported login autofill
  + CVE-2020-26963: History and Location interfaces could have been used to hang the browser
  + CVE-2020-26964: Firefox for Android's Remote Debugging via USB could have been abused by untrusted apps on older versions of Android
  + CVE-2020-26965: Software keyboards may have remembered typed passwords
  + CVE-2020-26966: Single-word search queries were also broadcast to local network
  + CVE-2020-26967: Mutation Observers could break or confuse Firefox Screenshots feature
  + CVE-2020-26968: Memory safety bugs fixed in Firefox 83 and Firefox ESR 78.5
  + CVE-2020-26969: Memory safety bugs fixed in Firefox 83

* Tue Nov 10 2020 Alexey Gladkov <legion@altlinux.ru> 82.0.3-alt1
- New release (82.0.3).
- Security fixes:
  + CVE-2020-26950: Write side effects in MCallGetProperty opcode not accounted for

* Wed Oct 28 2020 Alexey Gladkov <legion@altlinux.ru> 82.0.1-alt1
- New release (82.0.1).

* Thu Oct 22 2020 Alexey Gladkov <legion@altlinux.ru> 82.0-alt1
- New release (82.0).
- Security fixes:
  + CVE-2020-15969: Use-after-free in usersctp
  + CVE-2020-15254: Undefined behavior in bounded channel of crossbeam rust crate
  + CVE-2020-15680: Presence of external protocol handlers could be determined through image tags
  + CVE-2020-15681: Multiple WASM threads may have overwritten each others' stub table entries
  + CVE-2020-15682: The domain associated with the prompt to open an external protocol could be spoofed to display the incorrect origin
  + CVE-2020-15683: Memory safety bugs fixed in Firefox 82 and Firefox ESR 78.4
  + CVE-2020-15684: Memory safety bugs fixed in Firefox 82

* Wed Oct 14 2020 Alexey Gladkov <legion@altlinux.ru> 81.0.2-alt1
- New release (81.0.2).

* Sun Oct 04 2020 Alexey Gladkov <legion@altlinux.ru> 81.0.1-alt1
- New release (81.0.1).

* Sun Sep 27 2020 Alexey Gladkov <legion@altlinux.ru> 81.0-alt1
- New release (81.0).
- Build on all architectures.
- Security fixes:
  + CVE-2020-15675: Use-After-Free in WebGL
  + CVE-2020-15677: Download origin spoofing via redirect
  + CVE-2020-15676: XSS when pasting attacker-controlled data into a contenteditable element
  + CVE-2020-15678: When recursing through layers while scrolling, an iterator may have become invalid, resulting in a potential use-after-free scenario
  + CVE-2020-15673: Memory safety bugs fixed in Firefox 81 and Firefox ESR 78.3
  + CVE-2020-15674: Memory safety bugs fixed in Firefox 81

* Tue Sep 08 2020 Alexey Gladkov <legion@altlinux.ru> 80.0.1-alt1
- New release (80.0.1).

* Thu Aug 27 2020 Alexey Gladkov <legion@altlinux.ru> 80.0-alt1
- New release (80.0).
- Security fixes:
  + CVE-2020-15663: Downgrade attack on the Mozilla Maintenance Service could have resulted in escalation of privilege
  + CVE-2020-15664: Attacker-induced prompt for extension installation
  + CVE-2020-12401: Timing-attack on ECDSA signature generation
  + CVE-2020-6829: P-384 and P-521 vulnerable to an electro-magnetic side channel attack on signature generation
  + CVE-2020-12400: P-384 and P-521 vulnerable to a side channel attack on modular inversion
  + CVE-2020-15665: Address bar not reset when choosing to stay on a page after the beforeunload dialog is shown
  + CVE-2020-15666: MediaError message property leaks cross-origin response status
  + CVE-2020-15667: Heap overflow when processing an update file
  + CVE-2020-15668: Data Race when reading certificate information
  + CVE-2020-15670: Memory safety bugs fixed in Firefox 80 and Firefox ESR 78.2

* Mon Aug 17 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 79.0-alt2
- rebuilt for armh

* Thu Jul 30 2020 Alexey Gladkov <legion@altlinux.ru> 79.0-alt1
- New release (79.0).
- ExcludeArch armh ppc64le
- Security fixes:
  + CVE-2020-15652: Potential leak of redirect targets when loading scripts in a worker
  + CVE-2020-6514: WebRTC data channel leaks internal address to peer
  + CVE-2020-15655: Extension APIs could be used to bypass Same-Origin Policy
  + CVE-2020-15653: Bypassing iframe sandbox when allowing popups
  + CVE-2020-6463: Use-after-free in ANGLE gl::Texture::onUnbindAsSamplerTexture
  + CVE-2020-15656: Type confusion for special arguments in IonMonkey
  + CVE-2020-15658: Overriding file type when saving to disk
  + CVE-2020-15657: DLL hijacking due to incorrect loading path
  + CVE-2020-15654: Custom cursor can overlay user interface
  + CVE-2020-15659: Memory safety bugs fixed in Firefox 79

* Mon Jul 13 2020 Alexey Gladkov <legion@altlinux.ru> 78.0.2-alt1
- New release (78.0.2).
- Security fixes:
  + MFSA-2020-0003: X-Frame-Options bypass using object or embed tags

* Sat Jul 04 2020 Alexey Gladkov <legion@altlinux.ru> 78.0.1-alt1
- New release (78.0.1).
- Security fixes:
  + CVE-2020-12415: AppCache manifest poisoning due to url encoded character processing
  + CVE-2020-12416: Use-after-free in WebRTC VideoBroadcaster
  + CVE-2020-12417: Memory corruption due to missing sign-extension for ValueTags on ARM64
  + CVE-2020-12418: Information disclosure due to manipulated URL object
  + CVE-2020-12419: Use-after-free in nsGlobalWindowInner
  + CVE-2020-12420: Use-After-Free when trying to connect to a STUN server
  + CVE-2020-12402: RSA Key Generation vulnerable to side-channel attack
  + CVE-2020-12421: Add-On updates did not respect the same certificate trust rules as software updates
  + CVE-2020-12422: Integer overflow in nsJPEGEncoder::emptyOutputBuffer
  + CVE-2020-12423: DLL Hijacking due to searching %%PATH%% for a library
  + CVE-2020-12424: WebRTC permission prompt could have been bypassed by a compromised content process
  + CVE-2020-12425: Out of bound read in Date.parse()
  + CVE-2020-12426: Memory safety bugs fixed in Firefox 78

* Tue Jun 23 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 77.0.1-alt2
- fixed packaging on so-called armh

* Thu Jun 04 2020 Alexey Gladkov <legion@altlinux.ru> 77.0.1-alt1
- New release (77.0.1).
- Security fixes:
  + CVE-2020-12399: Timing attack on DSA signatures in NSS library
  + CVE-2020-12405: Use-after-free in SharedWorkerService
  + CVE-2020-12406: JavaScript type confusion with NativeTypes
  + CVE-2020-12407: WebRender leaking GPU memory when using border-image CSS directive
  + CVE-2020-12408: URL spoofing when using IP addresses
  + CVE-2020-12409: URL spoofing with unicode characters
  + CVE-2020-12410: Memory safety bugs fixed in Firefox 77 and Firefox ESR 68.9
  + CVE-2020-12411: Memory safety bugs fixed in Firefox 77

* Fri May 08 2020 Alexey Gladkov <legion@altlinux.ru> 76.0.1-alt1
- New release (76.0.1).

* Wed May 06 2020 Alexey Gladkov <legion@altlinux.ru> 76.0-alt1
- New release (76.0).
- Security fixes:
  + CVE-2020-12387: Use-after-free during worker shutdown
  + CVE-2020-12388: Sandbox escape with improperly guarded Access Tokens
  + CVE-2020-12389: Sandbox escape with improperly separated process types
  + CVE-2020-6831: Buffer overflow in SCTP chunk input validation
  + CVE-2020-12390: Incorrect serialization of nsIPrincipal.origin for IPv6 addresses
  + CVE-2020-12391: Content-Security-Policy bypass using object elements
  + CVE-2020-12392: Arbitrary local file access with 'Copy as cURL'
  + CVE-2020-12393: Devtools' 'Copy as cURL' feature did not fully escape website-controlled data, potentially leading to command injection
  + CVE-2020-12394: URL spoofing in location bar when unfocussed
  + CVE-2020-12395: Memory safety bugs fixed in Firefox 76 and Firefox ESR 68.8
  + CVE-2020-12396: Memory safety bugs fixed in Firefox 76

* Wed Apr 08 2020 Alexey Gladkov <legion@altlinux.ru> 75.0-alt1
- New release (75.0).
- Security fixes:
  + CVE-2020-6821: Uninitialized memory could be read when using the WebGL copyTexSubImage method
  + CVE-2020-6822: Out of bounds write in GMPDecodeData when processing large images
  + CVE-2020-6823: Malicious Extension could obtain auth codes from OAuth login flows
  + CVE-2020-6824: Generated passwords may be identical on the same site between separate private browsing sessions
  + CVE-2020-6825: Memory safety bugs fixed in Firefox 75 and Firefox ESR 68.7
  + CVE-2020-6826: Memory safety bugs fixed in Firefox 75

* Thu Mar 12 2020 Alexey Gladkov <legion@altlinux.ru> 74.0-alt1
- New release (74.0).
- Security fixes:
  + CVE-2020-6805: Use-after-free when removing data about origins
  + CVE-2020-6806: BodyStream::OnInputStreamReady was missing protections against state confusion
  + CVE-2020-6807: Use-after-free in cubeb during stream destruction
  + CVE-2020-6808: URL Spoofing via javascript: URL
  + CVE-2020-6809: Web Extensions with the all-urls permission could access local files
  + CVE-2020-6810: Focusing a popup while in fullscreen could have obscured the fullscreen notification
  + CVE-2020-6811: Devtools' 'Copy as cURL' feature did not fully escape website-controlled data, potentially leading to command injection
  + CVE-2019-20503: Out of bounds reads in sctp_load_addresses_from_init
  + CVE-2020-6812: The names of AirPods with personally identifiable information were exposed to websites with camera or microphone permission
  + CVE-2020-6813: @import statements in CSS could bypass the Content Security Policy nonce feature
  + CVE-2020-6814: Memory safety bugs fixed in Firefox 74 and Firefox ESR 68.6
  + CVE-2020-6815: Memory and script safety bugs fixed in Firefox 74

* Wed Feb 19 2020 Alexey Gladkov <legion@altlinux.ru> 73.0.1-alt1
- New release (73.0.1).

* Mon Feb 17 2020 Alexey Gladkov <legion@altlinux.ru> 73.0-alt1
- New release (73.0).
- Security fixes:
  + CVE-2020-6796: Missing bounds check on shared memory read in the parent process
  + CVE-2020-6797: Extensions granted downloads.open permission could open arbitrary applications on Mac OSX
  + CVE-2020-6798: Incorrect parsing of template tag could result in JavaScript injection
  + CVE-2020-6799: Arbitrary code execution when opening pdf links from other applications, when Firefox is configured as default pdf reader
  + CVE-2020-6800: Memory safety bugs fixed in Firefox 73 and Firefox ESR 68.5
  + CVE-2020-6801: Memory safety bugs fixed in Firefox 73

* Thu Jan 23 2020 Alexey Gladkov <legion@altlinux.ru> 72.0.2-alt1
- New release (72.0.2).
- Security fixes:
  + CVE-2019-17015: Memory corruption in parent process during new content process initialization on Windows
  + CVE-2019-17016: Bypass of @namespace CSS sanitization during pasting
  + CVE-2019-17017: Type Confusion in XPCVariant.cpp
  + CVE-2019-17018: Windows Keyboard in Private Browsing Mode may retain word suggestions
  + CVE-2019-17019: Python files could be inadvertently executed upon opening a download
  + CVE-2019-17020: Content Security Policy not applied to XSL stylesheets applied to XML documents
  + CVE-2019-17021: Heap address disclosure in parent process during content process initialization on Windows
  + CVE-2019-17022: CSS sanitization does not escape HTML tags
  + CVE-2019-17023: NSS may negotiate TLS 1.2 or below after a TLS 1.3 HelloRetryRequest had been sent
  + CVE-2019-17024: Memory safety bugs fixed in Firefox 72 and Firefox ESR 68.4
  + CVE-2019-17025: Memory safety bugs fixed in Firefox 72
  + CVE-2019-17026: IonMonkey type confusion with StoreElementHole and FallibleStoreElement

* Thu Dec 05 2019 Alexey Gladkov <legion@altlinux.ru> 71.0-alt1
- New release (71.0).
- Update license tag.
- Security fixes:
  + CVE-2019-11756: Use-after-free of SFTKSession object
  + CVE-2019-17008: Use-after-free in worker destruction
  + CVE-2019-13722: Stack corruption due to incorrect number of arguments in WebRTC code
  + CVE-2019-11745: Out of bounds write in NSS when encrypting with a block cipher
  + CVE-2019-17014: Dragging and dropping a cross-origin resource, incorrectly loaded as an image, could result in information disclosure
  + CVE-2019-17009: Updater temporary files accessible to unprivileged processes
  + CVE-2019-17010: Use-after-free when performing device orientation checks
  + CVE-2019-17005: Buffer overflow in plain text serializer
  + CVE-2019-17011: Use-after-free when retrieving a document in antitracking
  + CVE-2019-17012: Memory safety bugs fixed in Firefox 71 and Firefox ESR 68.3
  + CVE-2019-17013: Memory safety bugs fixed in Firefox 71

* Thu Oct 31 2019 Alexey Gladkov <legion@altlinux.ru> 70.0.1-alt1
- New release (70.0.1).
- Builtin ru, kk, uk locales.

* Mon Oct 28 2019 Alexey Gladkov <legion@altlinux.ru> 70.0-alt1
- New release (70.0).
- Fixed:
  + CVE-2018-6156: Heap buffer overflow in FEC processing in WebRTC
  + CVE-2019-15903: Heap overflow in expat library in XML_GetCurrentLineNumber
  + CVE-2019-11757: Use-after-free when creating index updates in IndexedDB
  + CVE-2019-11759: Stack buffer overflow in HKDF output
  + CVE-2019-11760: Stack buffer overflow in WebRTC networking
  + CVE-2019-11761: Unintended access to a privileged JSONView object
  + CVE-2019-11762: document.domain-based origin isolation has same-origin-property violation
  + CVE-2019-11763: Incorrect HTML parsing results in XSS bypass technique
  + CVE-2019-11765: Incorrect permissions could be granted to a website
  + CVE-2019-17000: CSP bypass using object tag with data: URI
  + CVE-2019-17001: CSP bypass using object tag when script-src 'none' is specified
  + CVE-2019-17002: upgrade-insecure-requests was not being honored for links dragged and dropped
  + CVE-2019-11764: Memory safety bugs fixed in Firefox 70 and Firefox ESR 68.2

* Fri Oct 04 2019 Alexey Gladkov <legion@altlinux.ru> 69.0.2-alt1
- New release (69.0.2).

* Fri Sep 27 2019 Alexey Gladkov <legion@altlinux.ru> 69.0.1-alt1
- New release (69.0.1).
- Fixed:
  + CVE-2019-11754: Pointer Lock is enabled with no user notification

* Wed Sep 11 2019 Alexey Gladkov <legion@altlinux.ru> 69.0-alt1
- New release (69.0).
- Fixed:
  + CVE-2019-11751: Malicious code execution through command line parameters
  + CVE-2019-11746: Use-after-free while manipulating video
  + CVE-2019-11744: XSS by breaking out of title and textarea elements using innerHTML
  + CVE-2019-11742: Same-origin policy violation with SVG filters and canvas to steal cross-origin images
  + CVE-2019-11736: File manipulation and privilege escalation in Mozilla Maintenance Service
  + CVE-2019-11753: Privilege escalation with Mozilla Maintenance Service in custom Firefox installation location
  + CVE-2019-11752: Use-after-free while extracting a key value in IndexedDB
  + CVE-2019-9812: Sandbox escape through Firefox Sync
  + CVE-2019-11741: Isolate addons.mozilla.org and accounts.firefox.com
  + CVE-2019-11743: Cross-origin access to unload event attributes
  + CVE-2019-11748: Persistence of WebRTC permissions in a third party context
  + CVE-2019-11749: Camera information available without prompting using getUserMedia
  + CVE-2019-5849: Out-of-bounds read in Skia
  + CVE-2019-11750: Type confusion in Spidermonkey
  + CVE-2019-11737: Content security policy directives ignore port and path if host is a wildcard
  + CVE-2019-11738: Content security policy bypass through hash-based sources in directives
  + CVE-2019-11747: 'Forget about this site' removes sites from pre-loaded HSTS list
  + CVE-2019-11734: Memory safety bugs fixed in Firefox 69
  + CVE-2019-11735: Memory safety bugs fixed in Firefox 69 and Firefox ESR 68.1
  + CVE-2019-11740: Memory safety bugs fixed in Firefox 69, Firefox ESR 68.1, and Firefox ESR 60.9

* Thu Aug 01 2019 Alexey Gladkov <legion@altlinux.ru> 68.0.1-alt1
- New release (68.0.1).

* Thu Jul 11 2019 Alexey Gladkov <legion@altlinux.ru> 68.0-alt1
- New release (68.0).
- Fixed:
  + CVE-2019-9811: Sandbox escape via installation of malicious language pack
  + CVE-2019-11711: Script injection within domain through inner window reuse
  + CVE-2019-11712: Cross-origin POST requests can be made with NPAPI plugins by following 308 redirects
  + CVE-2019-11713: Use-after-free with HTTP/2 cached stream
  + CVE-2019-11714: NeckoChild can trigger crash when accessed off of main thread
  + CVE-2019-11729: Empty or malformed p256-ECDH public keys may trigger a segmentation fault
  + CVE-2019-11715: HTML parsing error can contribute to content XSS
  + CVE-2019-11716: globalThis not enumerable until accessed
  + CVE-2019-11717: Caret character improperly escaped in origins
  + CVE-2019-11718: Activity Stream writes unsanitized content to innerHTML
  + CVE-2019-11719: Out-of-bounds read when importing curve25519 private key
  + CVE-2019-11720: Character encoding XSS vulnerability
  + CVE-2019-11721: Domain spoofing through unicode latin 'kra' character
  + CVE-2019-11730: Same-origin policy treats all files in a directory as having the same-origin
  + CVE-2019-11723: Cookie leakage during add-on fetching across private browsing boundaries
  + CVE-2019-11724: Retired site input.mozilla.org has remote troubleshooting permissions
  + CVE-2019-11725: Websocket resources bypass safebrowsing protections
  + CVE-2019-11727: PKCS#1 v1.5 signatures can be used for TLS 1.3
  + CVE-2019-11728: Port scanning through Alt-Svc header
  + CVE-2019-11710: Memory safety bugs fixed in Firefox 68
  + CVE-2019-11709: Memory safety bugs fixed in Firefox 68 and Firefox ESR 60.8

* Mon Jul 01 2019 Gleb F-Malinovskiy <glebfm@altlinux.org> 67.0.4-alt2
- Added ppc64le support.
- spec: cleaned up rpm-build internal macros.

* Fri Jun 21 2019 Alexey Gladkov <legion@altlinux.ru> 67.0.4-alt1
- New release (67.0.4).
- Fixed:
 + CVE-2019-11708: sandbox escape using Prompt:Open

* Wed Jun 19 2019 Alexey Gladkov <legion@altlinux.ru> 67.0.3-alt1
- New release (67.0.3).
- Fixed:
  + CVE-2019-11707: Type confusion in Array.pop

* Tue Jun 18 2019 Alexey Gladkov <legion@altlinux.ru> 67.0.2-alt1
- New release (67.0.2).
- Fixed:
  + CVE-2019-11702: IE protocols can be used to open known local files

* Wed Jun 05 2019 Alexey Gladkov <legion@altlinux.ru> 67.0.1-alt1
- New release (67.0.1).

* Wed May 22 2019 Alexey Gladkov <legion@altlinux.ru> 67.0-alt1
- New release (67.0).
- Fixed:
  + CVE-2019-9815: Disable hyperthreading on content JavaScript threads on macOS
  + CVE-2019-9816: Type confusion with object groups and UnboxedObjects
  + CVE-2019-9817: Stealing of cross-domain images using canvas
  + CVE-2019-9818: Use-after-free in crash generation server
  + CVE-2019-9819: Compartment mismatch with fetch API
  + CVE-2019-9820: Use-after-free of ChromeEventHandler by DocShell
  + CVE-2019-9821: Use-after-free in AssertWorkerThread
  + CVE-2019-11691: Use-after-free in XMLHttpRequest
  + CVE-2019-11692: Use-after-free removing listeners in the event listener manager
  + CVE-2019-11693: Buffer overflow in WebGL bufferdata on Linux
  + CVE-2019-7317: Use-after-free in png_image_free of libpng library
  + CVE-2019-11694: Uninitialized memory memory leakage in Windows sandbox
  + CVE-2019-11695: Custom cursor can render over user interface outside of web content
  + CVE-2019-11696: Java web start .JNLP files are not recognized as executable files for download prompts
  + CVE-2019-11697: Pressing key combinations can bypass installation prompt delays and install extensions
  + CVE-2019-11698: Theft of user history data through drag and drop of hyperlinks to and from bookmarks
  + CVE-2019-11700: res: protocol can be used to open known local files
  + CVE-2019-11699: Incorrect domain name highlighting during page navigation
  + CVE-2019-11701: webcal: protocol default handler loads vulnerable web page
  + CVE-2019-9814: Memory safety bugs fixed in Firefox 67
  + CVE-2019-9800: Memory safety bugs fixed in Firefox 67 and Firefox ESR 60.7

* Wed May 08 2019 Alexey Gladkov <legion@altlinux.ru> 66.0.5-alt1
- New release (66.0.5).

* Fri Apr 12 2019 Alexey Gladkov <legion@altlinux.ru> 66.0.3-alt1
- New release (66.0.3).

* Tue Apr 02 2019 Alexey Gladkov <legion@altlinux.ru> 66.0.1-alt2
- Incease minimum version of nspr, nss.
- Improve firefox-wayland startup script.

* Wed Mar 27 2019 Alexey Gladkov <legion@altlinux.ru> 66.0.1-alt1
- New release (66.0.1).
- Use cairo-gtk3-wayland toolkit.
- Add firefox-wayland sub-package.
- Fixed:
  + CVE-2019-9790: Use-after-free when removing in-use DOM elements
  + CVE-2019-9791: Type inference is incorrect for constructors entered through on-stack replacement with IonMonkey
  + CVE-2019-9792: IonMonkey leaks JS_OPTIMIZED_OUT magic value to script
  + CVE-2019-9793: Improper bounds checks when Spectre mitigations are disabled
  + CVE-2019-9794: Command line arguments not discarded during execution
  + CVE-2019-9795: Type-confusion in IonMonkey JIT compiler
  + CVE-2019-9796: Use-after-free with SMIL animation controller
  + CVE-2019-9797: Cross-origin theft of images with createImageBitmap
  + CVE-2019-9798: Library is loaded from world writable APITRACE_LIB location
  + CVE-2019-9799: Information disclosure via IPC channel messages
  + CVE-2019-9801: Windows programs that are not 'URL Handlers' are exposed to web content
  + CVE-2019-9802: Chrome process information leak
  + CVE-2019-9803: Upgrade-Insecure-Requests incorrectly enforced for same-origin navigation
  + CVE-2019-9804: Code execution through 'Copy as cURL' in Firefox Developer Tools on macOS
  + CVE-2019-9805: Potential use of uninitialized memory in Prio
  + CVE-2019-9806: Denial of service through successive FTP authorization prompts
  + CVE-2019-9807: Text sent through FTP connection can be incorporated into alert messages
  + CVE-2019-9809: Denial of service through FTP modal alert error messages
  + CVE-2019-9808: WebRTC permissions can display incorrect origin with data: and blob: URLs
  + CVE-2019-9789: Memory safety bugs fixed in Firefox 66
  + CVE-2019-9788: Memory safety bugs fixed in Firefox 66 and Firefox ESR 60.6
  + CVE-2019-9810: IonMonkey MArraySlice has incorrect alias information
  + CVE-2019-9813: Ionmonkey type confusion with __proto__ mutations

* Sat Mar 02 2019 Alexey Gladkov <legion@altlinux.ru> 65.0.2-alt1
- New release (65.0.2).
- Use libvpx5.

* Tue Feb 19 2019 Alexey Gladkov <legion@altlinux.ru> 65.0.1-alt1
- New release (65.0.1).
- Fixed:
  + CVE-2018-18356: Use-after-free in Skia
  + CVE-2019-5785: Integer overflow in Skia
  + CVE-2018-18511: Cross-origin theft of images with ImageBitmapRenderingContext

* Thu Jan 31 2019 Alexey Gladkov <legion@altlinux.ru> 65.0-alt1
- New release (65.0).
- Fixed:
  + CVE-2018-18500: Use-after-free parsing HTML5 stream
  + CVE-2018-18503: Memory corruption with Audio Buffer
  + CVE-2018-18504: Memory corruption and out-of-bounds read of texture client buffer
  + CVE-2018-18505: Privilege escalation through IPC channel messages
  + CVE-2018-18506: Proxy Auto-Configuration file can define localhost access to be proxied
  + CVE-2018-18502: Memory safety bugs fixed in Firefox 65
  + CVE-2018-18501: Memory safety bugs fixed in Firefox 65 and Firefox ESR 60.5

* Mon Dec 31 2018 Alexey Gladkov <legion@altlinux.ru> 64.0-alt2
- Rebuilt with clang7.0.

* Thu Dec 20 2018 Alexey Gladkov <legion@altlinux.ru> 64.0-alt1
- New release (64.0).
- Fixed:
  + CVE-2018-12407: Buffer overflow with ANGLE library when using VertexBuffer11 module
  + CVE-2018-17466: Buffer overflow and out-of-bounds read in ANGLE library with TextureStorage11
  + CVE-2018-18492: Use-after-free with select element
  + CVE-2018-18493: Buffer overflow in accelerated 2D canvas with Skia
  + CVE-2018-18494: Same-origin policy violation using location attribute and performance.getEntries to steal cross-origin URLs
  + CVE-2018-18495: WebExtension content scripts can be loaded in about: pages
  + CVE-2018-18496: Embedded feed preview page can be abused for clickjacking
  + CVE-2018-18497: WebExtensions can load arbitrary URLs through pipe separators
  + CVE-2018-18498: Integer overflow when calculating buffer sizes for images
  + CVE-2018-12406: Memory safety bugs fixed in Firefox 64
  + CVE-2018-12405: Memory safety bugs fixed in Firefox 64 and Firefox ESR 60.4

* Fri Nov 23 2018 Alexey Gladkov <legion@altlinux.ru> 63.0.3-alt1
- New release (63.0.3).

* Tue Nov 13 2018 Alexey Gladkov <legion@altlinux.ru> 63.0.1-alt1
- New release (63.0.1).
- Fixed:
  + CVE-2018-12391: HTTP Live Stream audio data is accessible cross-origin
  + CVE-2018-12392: Crash with nested event loops
  + CVE-2018-12393: Integer overflow during Unicode conversion while loading JavaScript
  + CVE-2018-12395: WebExtension bypass of domain restrictions through header rewriting
  + CVE-2018-12396: WebExtension content scripts can execute in disallowed contexts
  + CVE-2018-12397: Missing warning prompt when WebExtension requests local file access
  + CVE-2018-12398: CSP bypass through stylesheet injection in resource URIs
  + CVE-2018-12399: Spoofing of protocol registration notification bar
  + CVE-2018-12400: Favicons are cached in private browsing mode on Firefox for Android
  + CVE-2018-12401: DOS attack through special resource URI parsing
  + CVE-2018-12402: SameSite cookies leak when pages are explicitly saved
  + CVE-2018-12403: Mixed content warning is not displayed when HTTPS page loads a favicon over HTTP
  + CVE-2018-12388: Memory safety bugs fixed in Firefox 63
  + CVE-2018-12390: Memory safety bugs fixed in Firefox 63 and Firefox ESR 60.3

* Thu Oct 04 2018 Alexey Gladkov <legion@altlinux.ru> 62.0.3-alt1
- New release (62.0.3).
- Fixed:
  + CVE-2018-12386: Type confusion in JavaScript
  + CVE-2018-12387: A vulnerability where the JavaScript JIT compiler
  + CVE-2018-12385: Crash in TransportSecurityInfo due to cached data
  + CVE-2018-12377: Use-after-free in refresh driver timers
  + CVE-2018-12378: Use-after-free in IndexedDB
  + CVE-2018-12379: Out-of-bounds write with malicious MAR file
  + CVE-2017-16541: Proxy bypass using automount and autofs
  + CVE-2018-12381: Dragging and dropping Outlook email message results in page navigation
  + CVE-2018-12382: Addressbar spoofing with javascript URI on Firefox for Android
  + CVE-2018-12383: Setting a master password post-Firefox 58 does not delete unencrypted previously stored passwords
  + CVE-2018-12375: Memory safety bugs fixed in Firefox 62
  + CVE-2018-12376: Memory safety bugs fixed in Firefox 62 and Firefox ESR 60.2

* Fri Jul 06 2018 Alexey Gladkov <legion@altlinux.ru> 61.0.1-alt1
- New release (61.0.1).

* Mon Jul 02 2018 Alexey Gladkov <legion@altlinux.ru> 61.0-alt1
- New release (61.0).
- Fixed:
  + CVE-2018-12359: Buffer overflow using computed size of canvas element
  + CVE-2018-12360: Use-after-free when using focus()
  + CVE-2018-12361: Integer overflow in SwizzleData
  + CVE-2018-12358: Same-origin bypass using service worker and redirection
  + CVE-2018-12362: Integer overflow in SSSE3 scaler
  + CVE-2018-5156: Media recorder segmentation fault when track type is changed during capture
  + CVE-2018-12363: Use-after-free when appending DOM nodes
  + CVE-2018-12364: CSRF attacks through 307 redirects and NPAPI plugins
  + CVE-2018-12365: Compromised IPC child process can list local filenames
  + CVE-2018-12371: Integer overflow in Skia library during edge builder allocation
  + CVE-2018-12366: Invalid data handling during QCMS transformations
  + CVE-2018-12367: Timing attack mitigation of PerformanceNavigationTiming
  + CVE-2018-12368: No warning when opening executable SettingContent-ms files
  + CVE-2018-12369: WebExtension security permission checks bypassed by embedded experiments
  + CVE-2018-12370: SameSite cookie protections bypassed when exiting Reader View
  + CVE-2018-5186: Memory safety bugs fixed in Firefox 61
  + CVE-2018-5187: Memory safety bugs fixed in Firefox 60 and Firefox ESR 60.1
  + CVE-2018-5188: Memory safety bugs fixed in Firefox 60, Firefox ESR 60.1, and Firefox ESR 52.9

* Thu Jun 07 2018 Alexey Gladkov <legion@altlinux.ru> 60.0.2-alt1
- New release (60.0.2).
- Fixed:
  + CVE-2018-6126: Heap buffer overflow rasterizing paths in SVG with Skia

* Thu May 17 2018 Alexey Gladkov <legion@altlinux.ru> 60.0.1-alt1
- New release (60.0.1).
- Fixed:
  + CVE-2018-5154: Use-after-free with SVG animations and clip paths
  + CVE-2018-5155: Use-after-free with SVG animations and text paths
  + CVE-2018-5157: Same-origin bypass of PDF Viewer to view protected PDF files
  + CVE-2018-5158: Malicious PDF can inject JavaScript into PDF Viewer
  + CVE-2018-5159: Integer overflow and out-of-bounds write in Skia
  + CVE-2018-5160: Uninitialized memory use by WebRTC encoder
  + CVE-2018-5152: WebExtensions information leak through webRequest API
  + CVE-2018-5153: Out-of-bounds read in mixed content websocket messages
  + CVE-2018-5163: Replacing cached data in JavaScript Start-up Bytecode Cache
  + CVE-2018-5164: CSP not applied to all multipart content sent with multipart/x-mixed-replace
  + CVE-2018-5166: WebExtension host permission bypass through filterReponseData
  + CVE-2018-5167: Improper linkification of chrome: and javascript: content in web console and JavaScript debugger
  + CVE-2018-5168: Lightweight themes can be installed without user interaction
  + CVE-2018-5169: Dragging and dropping link text onto home button can set home page to include chrome pages
  + CVE-2018-5172: Pasted script from clipboard can run in the Live Bookmarks page or PDF viewer
  + CVE-2018-5173: File name spoofing of Downloads panel with Unicode characters
  + CVE-2018-5174: Windows Defender SmartScreen UI runs with less secure behavior for downloaded files in Windows 10 April 2018 Update
  + CVE-2018-5175: Universal CSP bypass on sites using strict-dynamic in their policies
  + CVE-2018-5176: JSON Viewer script injection
  + CVE-2018-5177: Buffer overflow in XSLT during number formatting
  + CVE-2018-5165: Checkbox for enabling Flash protected mode is inverted in 32-bit Firefox
  + CVE-2018-5180: heap-use-after-free in mozilla::WebGLContext::DrawElementsInstanced
  + CVE-2018-5181: Local file can be displayed in noopener tab through drag and drop of hyperlink
  + CVE-2018-5182: Local file can be displayed from hyperlink dragged and dropped on addressbar
  + CVE-2018-5151: Memory safety bugs fixed in Firefox 60
  + CVE-2018-5150: Memory safety bugs fixed in Firefox 60 and Firefox ESR 52.8

* Fri Mar 30 2018 Alexey Gladkov <legion@altlinux.ru> 59.0.2-alt2
- Fix locale switch (ALT#34741)

* Tue Mar 27 2018 Alexey Gladkov <legion@altlinux.ru> 59.0.2-alt1
- New release (59.0.2).
- Fixed:
  + CVE-2018-5127: Buffer overflow manipulating SVG animatedPathSegList
  + CVE-2018-5128: Use-after-free manipulating editor selection ranges
  + CVE-2018-5129: Out-of-bounds write with malformed IPC messages
  + CVE-2018-5130: Mismatched RTP payload type can trigger memory corruption
  + CVE-2018-5131: Fetch API improperly returns cached copies of no-store/no-cache resources
  + CVE-2018-5132: WebExtension Find API can search privileged pages
  + CVE-2018-5133: Value of the app.support.baseURL preference is not properly sanitized
  + CVE-2018-5134: WebExtensions may use view-source: URLs to bypass content restrictions
  + CVE-2018-5135: WebExtension browserAction can inject scripts into unintended contexts
  + CVE-2018-5136: Same-origin policy violation with data: URL shared workers
  + CVE-2018-5137: Script content can access legacy extension non-contentaccessible resources
  + CVE-2018-5138: Android Custom Tab address spoofing through long domain names
  + CVE-2018-5140: Moz-icon images accessible to web content through moz-icon: protocol
  + CVE-2018-5141: DOS attack through notifications Push API
  + CVE-2018-5142: Media Capture and Streams API permissions display incorrect origin with data: and blob: URLs
  + CVE-2018-5143: Self-XSS pasting javascript: URL with embedded tab into addressbar
  + CVE-2018-5126: Memory safety bugs fixed in Firefox 59
  + CVE-2018-5125: Memory safety bugs fixed in Firefox 59 and Firefox ESR 52.7
  + CVE-2018-5146: Out of bounds memory write in libvorbis
  + CVE-2018-5147: Out of bounds memory write in libtremor
  + CVE-2018-5148: Use-after-free in compositor

* Thu Feb 22 2018 Alexey Gladkov <legion@altlinux.ru> 58.0.2-alt3
- Fix ALSA (ALT#34553).

* Mon Feb 19 2018 Alexey Gladkov <legion@altlinux.ru> 58.0.2-alt2
- Enable ALSA support.

* Sun Feb 11 2018 Alexey Gladkov <legion@altlinux.ru> 58.0.2-alt1
- New release (58.0.2).
- Fixed:
  + CVE-2018-5091: Use-after-free with DTMF timers
  + CVE-2018-5092: Use-after-free in Web Workers
  + CVE-2018-5093: Buffer overflow in WebAssembly during Memory/Table resizing
  + CVE-2018-5094: Buffer overflow in WebAssembly with garbage collection on uninitialized memory
  + CVE-2018-5095: Integer overflow in Skia library during edge builder allocation
  + CVE-2018-5097: Use-after-free when source document is manipulated during XSLT
  + CVE-2018-5098: Use-after-free while manipulating form input elements
  + CVE-2018-5099: Use-after-free with widget listener
  + CVE-2018-5100: Use-after-free when IsPotentiallyScrollable arguments are freed from memory
  + CVE-2018-5101: Use-after-free with floating first-letter style elements
  + CVE-2018-5102: Use-after-free in HTML media elements
  + CVE-2018-5103: Use-after-free during mouse event handling
  + CVE-2018-5104: Use-after-free during font face manipulation
  + CVE-2018-5105: WebExtensions can save and execute files on local file system without user prompts
  + CVE-2018-5106: Developer Tools can expose style editor information cross-origin through service worker
  + CVE-2018-5107: Printing process will follow symlinks for local file access
  + CVE-2018-5108: Manually entered blob URL can be accessed by subsequent private browsing tabs
  + CVE-2018-5109: Audio capture prompts and starts with incorrect origin attribution
  + CVE-2018-5110: Cursor can be made invisible on OS X
  + CVE-2018-5111: URL spoofing in addressbar through drag and drop
  + CVE-2018-5112: Extension development tools panel can open a non-relative URL in the panel
  + CVE-2018-5113: WebExtensions can load non-HTTPS pages with browser.identity.launchWebAuthFlow
  + CVE-2018-5114: The old value of a cookie changed to HttpOnly remains accessible to scripts
  + CVE-2018-5115: Background network requests can open HTTP authentication in unrelated foreground tabs
  + CVE-2018-5116: WebExtension ActiveTab permission allows cross-origin frame content access
  + CVE-2018-5117: URL spoofing with right-to-left text aligned left-to-right
  + CVE-2018-5118: Activity Stream images can attempt to load local content through file:
  + CVE-2018-5119: Reader view will load cross-origin content in violation of CORS headers
  + CVE-2018-5121: OS X Tibetan characters render incompletely in the addressbar
  + CVE-2018-5122: Potential integer overflow in DoCrypt
  + CVE-2018-5090: Memory safety bugs fixed in Firefox 58
  + CVE-2018-5089: Memory safety bugs fixed in Firefox 58 and Firefox ESR 52.6
  + CVE-2018-5124: Sanitize HTML fragments created for chrome-privileged documents

* Sat Jan 06 2018 Alexey Gladkov <legion@altlinux.ru> 57.0.4-alt1
- New release (57.0.4).
- Fixed:
  + Speculative execution side-channel attack ("Spectre")
  + CVE-2017-7845: Buffer overflow when drawing and validating elements with ANGLE library using Direct 3D 9

* Fri Dec 08 2017 Alexey Gladkov <legion@altlinux.ru> 57.0.1-alt2
- Enable dbus support (ALT#34275).
- Change chrome packaging format to omni (ALT#34285).

* Mon Dec 04 2017 Alexey Gladkov <legion@altlinux.ru> 57.0.1-alt1
- New release (57.0.1).

* Tue Nov 21 2017 Alexey Gladkov <legion@altlinux.ru> 57.0-alt1
- New release (57.0).
- Fixed:
  + CVE-2017-7828: Use-after-free of PressShell while restyling layout
  + CVE-2017-7830: Cross-origin URL information leak through Resource Timing API
  + CVE-2017-7831: Information disclosure of exposed properties on JavaScript proxy objects
  + CVE-2017-7832: Domain spoofing through use of dotless 'i' character followed by accent markers
  + CVE-2017-7833: Domain spoofing with Arabic and Indic vowel marker characters
  + CVE-2017-7834: data: URLs opened in new tabs bypass CSP protections
  + CVE-2017-7835: Mixed content blocking incorrectly applies with redirects
  + CVE-2017-7836: Pingsender dynamically loads libcurl on Linux and OS X
  + CVE-2017-7837: SVG loaded as <img> can use meta tags to set cookies
  + CVE-2017-7838: Failure of individual decoding of labels in international domain names triggers punycode display of entire IDN
  + CVE-2017-7839: Control characters before javascript: URLs defeats self-XSS prevention mechanism
  + CVE-2017-7840: Exported bookmarks do not strip script elements from user-supplied tags
  + CVE-2017-7842: Referrer Policy is not always respected for <link> elements
  + CVE-2017-7827: Memory safety bugs fixed in Firefox 57
  + CVE-2017-7826: Memory safety bugs fixed in Firefox 57 and Firefox ESR 52.5

* Sun Oct 08 2017 Alexey Gladkov <legion@altlinux.ru> 56.0-alt1
- New release (56.0).
- Fixed:
  + CVE-2017-7793: Use-after-free with Fetch API
  + CVE-2017-7817: Firefox for Android address bar spoofing through fullscreen mode
  + CVE-2017-7818: Use-after-free during ARIA array manipulation
  + CVE-2017-7819: Use-after-free while resizing images in design mode
  + CVE-2017-7824: Buffer overflow when drawing and validating elements with ANGLE
  + CVE-2017-7805: Use-after-free in TLS 1.2 generating handshake hashes
  + CVE-2017-7812: Drag and drop of malicious page content to the tab bar can open locally stored files
  + CVE-2017-7814: Blob and data URLs bypass phishing and malware protection warnings
  + CVE-2017-7813: Integer truncation in the JavaScript parser
  + CVE-2017-7825: OS X fonts render some Tibetan and Arabic unicode characters as spaces
  + CVE-2017-7815: Spoofing attack with modal dialogs on non-e10s installations
  + CVE-2017-7816: WebExtensions can load about: URLs in extension UI
  + CVE-2017-7821: WebExtensions can download and open non-executable files without user interaction
  + CVE-2017-7823: CSP sandbox directive did not create a unique origin
  + CVE-2017-7822: WebCrypto allows AES-GCM with 0-length IV
  + CVE-2017-7820: Xray wrapper bypass with new tab and web console
  + CVE-2017-7811: Memory safety bugs fixed in Firefox 56
  + CVE-2017-7810: Memory safety bugs fixed in Firefox 56 and Firefox ESR 52.4

* Tue Aug 29 2017 Alexey Gladkov <legion@altlinux.ru> 55.0.3-alt1
- New release (55.0.3).

* Sun Aug 13 2017 Alexey Gladkov <legion@altlinux.ru> 55.0.1-alt1
- New release (55.0.1).
- Fixed:
  + CVE-2017-7798: XUL injection in the style editor in devtools
  + CVE-2017-7800: Use-after-free in WebSockets during disconnection
  + CVE-2017-7801: Use-after-free with marquee during window resizing
  + CVE-2017-7809: Use-after-free while deleting attached editor DOM node
  + CVE-2017-7784: Use-after-free with image observers
  + CVE-2017-7802: Use-after-free resizing image elements
  + CVE-2017-7785: Buffer overflow manipulating ARIA attributes in DOM
  + CVE-2017-7786: Buffer overflow while painting non-displayable SVG
  + CVE-2017-7806: Use-after-free in layer manager with SVG
  + CVE-2017-7753: Out-of-bounds read with cached style data and pseudo-elements
  + CVE-2017-7787: Same-origin policy bypass with iframes through page reloads
  + CVE-2017-7807: Domain hijacking through AppCache fallback
  + CVE-2017-7792: Buffer overflow viewing certificates with an extremely long OID
  + CVE-2017-7804: Memory protection bypass through WindowsDllDetourPatcher
  + CVE-2017-7791: Spoofing following page navigation with data: protocol and modal alerts
  + CVE-2017-7808: CSP information leak with frame-ancestors containing paths
  + CVE-2017-7782: WindowsDllDetourPatcher allocates memory without DEP protections
  + CVE-2017-7781: Elliptic curve point addition error when using mixed Jacobian-affine coordinates
  + CVE-2017-7794: Linux file truncation via sandbox broker
  + CVE-2017-7803: CSP containing 'sandbox' improperly applied
  + CVE-2017-7799: Self-XSS XUL injection in about:webrtc
  + CVE-2017-7783: DOS attack through long username in URL
  + CVE-2017-7788: Sandboxed about:srcdoc iframes do not inherit CSP directives
  + CVE-2017-7789: Failure to enable HSTS when two STS headers are sent for a connection
  + CVE-2017-7790: Windows crash reporter reads extra memory for some non-null-terminated registry values
  + CVE-2017-7796: Windows updater can delete any file named update.log
  + CVE-2017-7797: Response header name interning leaks across origins
  + CVE-2017-7780: Memory safety bugs fixed in Firefox 55
  + CVE-2017-7779: Memory safety bugs fixed in Firefox 55 and Firefox ESR 52.3

* Wed Jul 12 2017 Alexey Gladkov <legion@altlinux.ru> 54.0.1-alt1
- New release (54.0.1).

* Sun Jun 25 2017 Alexey Gladkov <legion@altlinux.ru> 54.0-alt1
- New release (54.0).
- Fixed:
  + CVE-2017-5472: Use-after-free using destroyed node when regenerating trees
  + CVE-2017-7749: Use-after-free during docshell reloading
  + CVE-2017-7750: Use-after-free with track elements
  + CVE-2017-7751: Use-after-free with content viewer listeners
  + CVE-2017-7752: Use-after-free with IME input
  + CVE-2017-7754: Out-of-bounds read in WebGL with ImageInfo object
  + CVE-2017-7755: Privilege escalation through Firefox Installer with same directory DLL files
  + CVE-2017-7756: Use-after-free and use-after-scope logging XHR header errors
  + CVE-2017-7757: Use-after-free in IndexedDB
  + CVE-2017-7778: Vulnerabilities in the Graphite 2 library
  + CVE-2017-7758: Out-of-bounds read in Opus encoder
  + CVE-2017-7759: Android intent URLs can cause navigation to local file system
  + CVE-2017-7760: File manipulation and privilege escalation via callback parameter in Mozilla Windows Updater and Maintenance Service
  + CVE-2017-7761: File deletion and privilege escalation through Mozilla Maintenance Service helper.exe application
  + CVE-2017-7762: Addressbar spoofing in Reader mode
  + CVE-2017-7763: Mac fonts render some unicode characters as spaces
  + CVE-2017-7764: Domain spoofing with combination of Canadian Syllabics and other unicode blocks
  + CVE-2017-7765: Mark of the Web bypass when saving executable files
  + CVE-2017-7766: File execution and privilege escalation through updater.ini, Mozilla Windows Updater, and Mozilla Maintenance Service
  + CVE-2017-7767: Privilege escalation and arbitrary file overwrites through Mozilla Windows Updater and Mozilla Maintenance Service
  + CVE-2017-7768: 32 byte arbitrary file read through Mozilla Maintenance Service
  + CVE-2017-7770: Addressbar spoofing with JavaScript events and fullscreen mode
  + CVE-2017-5471: Memory safety bugs fixed in Firefox 54
  + CVE-2017-5470: Memory safety bugs fixed in Firefox 54 and Firefox ESR 52.2

* Sun May 07 2017 Alexey Gladkov <legion@altlinux.ru> 53.0.2-alt1
- New release (53.0.2).
- Fixed:
  + CVE-2017-5031: Use after free in ANGLE

* Mon May 01 2017 Alexey Gladkov <legion@altlinux.ru> 53.0-alt1
- New release (53.0).
- Built with internal hunspell.
- Fixed:
  + CVE-2017-5433: Use-after-free in SMIL animation functions
  + CVE-2017-5435: Use-after-free during transaction processing in the editor
  + CVE-2017-5436: Out-of-bounds write with malicious font in Graphite 2
  + CVE-2017-5461: Out-of-bounds write in Base64 encoding in NSS
  + CVE-2017-5459: Buffer overflow in WebGL
  + CVE-2017-5466: Origin confusion when reloading isolated data:text/html URL
  + CVE-2017-5434: Use-after-free during focus handling
  + CVE-2017-5432: Use-after-free in text input selection
  + CVE-2017-5460: Use-after-free in frame selection
  + CVE-2017-5438: Use-after-free in nsAutoPtr during XSLT processing
  + CVE-2017-5439: Use-after-free in nsTArray Length() during XSLT processing
  + CVE-2017-5440: Use-after-free in txExecutionState destructor during XSLT processing
  + CVE-2017-5441: Use-after-free with selection during scroll events
  + CVE-2017-5442: Use-after-free during style changes
  + CVE-2017-5464: Memory corruption with accessibility and DOM manipulation
  + CVE-2017-5443: Out-of-bounds write during BinHex decoding
  + CVE-2017-5444: Buffer overflow while parsing application/http-index-format content
  + CVE-2017-5446: Out-of-bounds read when HTTP/2 DATA frames are sent with incorrect data
  + CVE-2017-5447: Out-of-bounds read during glyph processing
  + CVE-2017-5465: Out-of-bounds read in ConvolvePixel
  + CVE-2017-5448: Out-of-bounds write in ClearKeyDecryptor
  + CVE-2016-10196: Vulnerabilities in Libevent library
  + CVE-2017-5454: Sandbox escape allowing file system read access through file picker
  + CVE-2017-5455: Sandbox escape through internal feed reader APIs
  + CVE-2017-5456: Sandbox escape allowing local file system access
  + CVE-2017-5469: Potential Buffer overflow in flex-generated code
  + CVE-2017-5445: Uninitialized values used while parsing application/http-index-format content
  + CVE-2017-5449: Crash during bidirectional unicode manipulation with animation
  + CVE-2017-5450: Addressbar spoofing using javascript: URI on Firefox for Android
  + CVE-2017-5451: Addressbar spoofing with onblur event
  + CVE-2017-5462: DRBG flaw in NSS
  + CVE-2017-5463: Addressbar spoofing through reader view on Firefox for Android
  + CVE-2017-5467: Memory corruption when drawing Skia content
  + CVE-2017-5452: Addressbar spoofing during scrolling with editable content on Firefox for Android
  + CVE-2017-5453: HTML injection into RSS Reader feed preview page through TITLE element
  + CVE-2017-5458: Drag and drop of javascript: URLs can allow for self-XSS
  + CVE-2017-5468: Incorrect ownership model for Private Browsing information
  + CVE-2017-5430: Memory safety bugs fixed in Firefox 53 and Firefox ESR 52.1
  + CVE-2017-5429: Memory safety bugs fixed in Firefox 53, Firefox ESR 45.9, and Firefox ESR 52.1

* Wed Mar 15 2017 Alexey Gladkov <legion@altlinux.ru> 52.0-alt1
- New release (52.0).
- Built with internal icu.
- Fixed:
  + CVE-2017-5400: asm.js JIT-spray bypass of ASLR and DEP
  + CVE-2017-5401: Memory Corruption when handling ErrorResult
  + CVE-2017-5402: Use-after-free working with events in FontFace objects
  + CVE-2017-5403: Use-after-free using addRange to add range to an incorrect root object
  + CVE-2017-5404: Use-after-free working with ranges in selections
  + CVE-2017-5406: Segmentation fault in Skia with canvas operations
  + CVE-2017-5407: Pixel and history stealing via floating-point timing side channel with SVG filters
  + CVE-2017-5410: Memory corruption during JavaScript garbage collection incremental sweeping
  + CVE-2017-5411: Use-after-free in Buffer Storage in libGLES
  + CVE-2017-5409: File deletion via callback parameter in Mozilla Windows Updater and Maintenance Service
  + CVE-2017-5408: Cross-origin reading of video captions in violation of CORS
  + CVE-2017-5412: Buffer overflow read in SVG filters
  + CVE-2017-5413: Segmentation fault during bidirectional operations
  + CVE-2017-5414: File picker can choose incorrect default directory
  + CVE-2017-5415: Addressbar spoofing through blob URL
  + CVE-2017-5416: Null dereference crash in HttpChannel
  + CVE-2017-5417: Addressbar spoofing by draging and dropping URLs
  + CVE-2017-5425: Overly permissive Gecko Media Plugin sandbox regular expression access
  + CVE-2017-5426: Gecko Media Plugin sandbox is not started if seccomp-bpf filter is running
  + CVE-2017-5427: Non-existent chrome.manifest file loaded during startup
  + CVE-2017-5418: Out of bounds read when parsing HTTP digest authorization responses
  + CVE-2017-5419: Repeated authentication prompts lead to DOS attack
  + CVE-2017-5420: Javascript: URLs can obfuscate addressbar location
  + CVE-2017-5405: FTP response codes can cause use of uninitialized values for ports
  + CVE-2017-5421: Print preview spoofing
  + CVE-2017-5422: DOS attack by using view-source: protocol repeatedly in one hyperlink
  + CVE-2017-5399: Memory safety bugs fixed in Firefox 52
  + CVE-2017-5398: Memory safety bugs fixed in Firefox 52 and Firefox ESR 45.8

* Wed Feb 08 2017 Alexey Gladkov <legion@altlinux.ru> 51.0.1-alt2
- Remove RPATH but began to use LD_LIBRARY_PATH (ALT#33085).

* Mon Jan 30 2017 Alexey Gladkov <legion@altlinux.ru> 51.0.1-alt1
- New release (51.0.1).
- Fixed:
  + CVE-2017-5375: Excessive JIT code allocation allows bypass of ASLR and DEP
  + CVE-2017-5376: Use-after-free in XSL
  + CVE-2017-5377: Memory corruption with transforms to create gradients in Skia
  + CVE-2017-5378: Pointer and frame data leakage of Javascript objects
  + CVE-2017-5379: Use-after-free in Web Animations
  + CVE-2017-5380: Potential use-after-free during DOM manipulations
  + CVE-2017-5390: Insecure communication methods in Developer Tools JSON viewer
  + CVE-2017-5389: WebExtensions can install additional add-ons via modified host requests
  + CVE-2017-5396: Use-after-free with Media Decoder
  + CVE-2017-5381: Certificate Viewer exporting can be used to navigate and save to arbitrary filesystem locations
  + CVE-2017-5382: Feed preview can expose privileged content errors and exceptions
  + CVE-2017-5383: Location bar spoofing with unicode characters
  + CVE-2017-5384: Information disclosure via Proxy Auto-Config (PAC)
  + CVE-2017-5385: Data sent in multipart channels ignores referrer-policy response headers
  + CVE-2017-5386: WebExtensions can use data: protocol to affect other extensions
  + CVE-2017-5394: Android location bar spoofing using fullscreen and JavaScript events
  + CVE-2017-5391: Content about: pages can load privileged about: pages
  + CVE-2017-5392: Weak references using multiple threads on weak proxy objects lead to unsafe memory usage
  + CVE-2017-5393: Remove addons.mozilla.org CDN from whitelist for mozAddonManager
  + CVE-2017-5395: Android location bar spoofing during scrolling
  + CVE-2017-5387: Disclosure of local file existence through TRACK tag error messages
  + CVE-2017-5388: WebRTC can be used to generate a large amount of UDP traffic for DDOS attacks
  + CVE-2017-5374: Memory safety bugs fixed in Firefox 51
  + CVE-2017-5373: Memory safety bugs fixed in Firefox 51 and Firefox ESR 45.7

* Thu Dec 15 2016 Alexey Gladkov <legion@altlinux.ru> 50.1.0-alt1
- New release (50.1.0).
- Fixed:
  + CVE-2016-9894: Buffer overflow in SkiaGL
  + CVE-2016-9899: Use-after-free while manipulating DOM events and audio elements
  + CVE-2016-9895: CSP bypass using marquee tag
  + CVE-2016-9896: Use-after-free with WebVR
  + CVE-2016-9897: Memory corruption in libGLES
  + CVE-2016-9898: Use-after-free in Editor while manipulating DOM subtrees
  + CVE-2016-9900: Restricted external resources can be loaded by SVG images through data URLs
  + CVE-2016-9904: Cross-origin information leak in shared atoms
  + CVE-2016-9901: Data from Pocket server improperly sanitized before execution
  + CVE-2016-9902: Pocket extension does not validate the origin of events
  + CVE-2016-9903: XSS injection vulnerability in add-ons SDK
  + CVE-2016-9080: Memory safety bugs fixed in Firefox 50.1
  + CVE-2016-9893: Memory safety bugs fixed in Firefox 50.1 and Firefox ESR 45.6

* Tue Dec  6 2016 Ivan Zakharyaschev <imz@altlinux.org> 50.0.2-alt2
- Precise calculation of the dependency on libgtk symbols (ALT#32297) and
  strict verification of unresolved symbols. (Thx legion@ for the original
  hack, which had to be removed in 44.0.2-alt3, but found to be restorable
  by ruslandh@'s work on strict unresolved symbols verification in palemoon.)

* Fri Dec 02 2016 Alexey Gladkov <legion@altlinux.ru> 50.0.2-alt1
- New release (50.0.2).
- Fixed:
  + CVE-2016-9078: data: URL can inherit wrong origin after an HTTP redirect
  + CVE-2016-9079: Use-after-free in SVG Animation

* Wed Nov 23 2016 Alexey Gladkov <legion@altlinux.ru> 50.0-alt2
- Set "system colors" off by default (ALT#32787).

* Wed Nov 16 2016 Alexey Gladkov <legion@altlinux.ru> 50.0-alt1
- New release (50.0).
- Fixed:
  + CVE-2016-5296: Heap-buffer-overflow WRITE in rasterize_edges_1
  + CVE-2016-5292: URL parsing causes crash
  + CVE-2016-5293: Write to arbitrary file with Mozilla Updater and Maintenance Service using updater.log hardlink
  + CVE-2016-5294: Arbitrary target directory for result files of update process
  + CVE-2016-5297: Incorrect argument length checking in JavaScript
  + CVE-2016-9064: Add-ons update must verify IDs match between current and new versions
  + CVE-2016-9065: Firefox for Android location bar spoofing using fullscreen
  + CVE-2016-9066: Integer overflow leading to a buffer overflow in nsScriptLoadHandler
  + CVE-2016-9067: heap-use-after-free in nsINode::ReplaceOrInsertBefore
  + CVE-2016-9068: heap-use-after-free in nsRefreshDriver
  + CVE-2016-9072: 64-bit NPAPI sandbox isn't enabled on fresh profile
  + CVE-2016-9075: WebExtensions can access the mozAddonManager API and use it to gain elevated privileges
  + CVE-2016-9077: Canvas filters allow feDisplacementMaps to be applied to cross-origin images, allowing timing attacks on them
  + CVE-2016-5291: Same-origin policy violation using local HTML file and saved shortcut file
  + CVE-2016-5295: Mozilla Maintenance Service: Ability to read arbitrary files as SYSTEM
  + CVE-2016-5298: SSL indicator can mislead the user about the real URL visited
  + CVE-2016-5299: Firefox AuthToken in broadcast protected with signature-level permission can be accessed by an application installed beforehand that defines the same permissions
  + CVE-2016-9061: API key (glocation) in broadcast protected with signature-level permission can be accessed by an application installed beforehand that defines the same permissions
  + CVE-2016-9062: Private browsing browser traces (Android) in browser.db and wal file
  + CVE-2016-9070: Sidebar bookmark can have reference to chrome window
  + CVE-2016-9073: windows.create schema doesn't specify "format": "relativeUrl"
  + CVE-2016-9074: Insufficient timing side-channel resistance in divSpoiler
  + CVE-2016-9076: select dropdown menu can be used for URL bar spoofing on e10s
  + CVE-2016-9063: Possible integer overflow to fix inside XML_Parse in Expat
  + CVE-2016-9071: Probe browser history via HSTS/301 redirect + CSP
  + CVE-2016-5289: Memory safety bugs fixed in Firefox 50
  + CVE-2016-5290: Memory safety bugs fixed in Firefox 50 and Firefox ESR 45.5

* Fri Oct 21 2016 Alexey Gladkov <legion@altlinux.ru> 49.0.2-alt1
- New release (49.0.2).
- Fixed:
  + CVE-2016-5287: Crash in nsTArray_base<T>::SwapArrayElements
  + CVE-2016-5288: Web content can read cache entries

* Tue Oct 04 2016 Alexey Gladkov <legion@altlinux.ru> 49.0.1-alt2
- Fix scrolling.

* Tue Sep 27 2016 Alexey Gladkov <legion@altlinux.ru> 49.0.1-alt1
- New release (49.0.1).
- Fixed:
  + CVE-2016-2827: Out-of-bounds read in mozilla::net::IsValidReferrerPolicy
  + CVE-2016-5270: Heap-buffer-overflow in nsCaseTransformTextRunFactory::TransformString
  + CVE-2016-5271: Out-of-bounds read in PropertyProvider::GetSpacingInternal
  + CVE-2016-5272: Bad cast in nsImageGeometryMixin
  + CVE-2016-5273: crash in mozilla::a11y::HyperTextAccessible::GetChildOffset
  + CVE-2016-5276: Heap-use-after-free in mozilla::a11y::DocAccessible::ProcessInvalidationList
  + CVE-2016-5274: use-after-free in nsFrameManager::CaptureFrameState
  + CVE-2016-5277: Heap-use-after-free in nsRefreshDriver::Tick
  + CVE-2016-5275: A buffer overflow when working with empty filters during canvas rendering
  + CVE-2016-5278: Heap-buffer-overflow in nsBMPEncoder::AddImageFrame
  + CVE-2016-5279: Full local path of files is available to web pages after drag and drop
  + CVE-2016-5280: Use-after-free in mozilla::nsTextNodeDirectionalityMap::RemoveElementFromMap
  + CVE-2016-5281: use-after-free in DOMSVGLength
  + CVE-2016-5282: Don't allow content to request favicons from non-whitelisted schemes
  + CVE-2016-5283: Iframe src fragment timing attack can reveal cross-origin data
  + CVE-2016-5284: Add-on update site certificate pin expiration
  + CVE-2016-5256: Memory safety bugs fixed in Firefox 49
  + CVE-2016-5257: Memory safety bugs fixed in Firefox 49 and Firefox ESR 45.4

* Tue Sep 06 2016 Alexey Gladkov <legion@altlinux.ru> 48.0.2-alt1
- New release (48.0.2).

* Sun Aug 28 2016 Alexey Gladkov <legion@altlinux.ru> 48.0.1-alt1
- New release (48.0.1).

* Fri Aug 05 2016 Alexey Gladkov <legion@altlinux.ru> 48.0-alt1
- New release (48.0).
- Fixed:
  + 2016-84 Information disclosure through Resource Timing API during page navigation
  + 2016-83 Spoofing attack through text injection into internal error pages
  + 2016-82 Addressbar spoofing with right-to-left characters on Firefox for Android
  + 2016-81 Information disclosure and local file manipulation through drag and drop
  + 2016-80 Same-origin policy violation using local HTML file and saved shortcut file
  + 2016-79 Use-after-free when applying SVG effects
  + 2016-78 Type confusion in display transformation
  + 2016-77 Buffer overflow in ClearKey Content Decryption Module (CDM) during video playback
  + 2016-76 Scripts on marquee tag can execute in sandboxed iframes
  + 2016-75 Integer overflow in WebSockets during data buffering
  + 2016-74 Form input type change from password to text can store plain text password in session restore file
  + 2016-73 Use-after-free in service workers with nested sync events
  + 2016-72 Use-after-free in DTLS during WebRTC session shutdown
  + 2016-71 Crash in incremental garbage collection in JavaScript
  + 2016-70 Use-after-free when using alt key and toplevel menus
  + 2016-69 Arbitrary file manipulation by local user through Mozilla updater and callback application path parameter
  + 2016-68 Out-of-bounds read during XML parsing in Expat library
  + 2016-67 Stack underflow during 2D graphics rendering
  + 2016-66 Location bar spoofing via data URLs with malformed/invalid mediatypes
  + 2016-65 Cairo rendering crash due to memory allocation issue with FFmpeg 0.10
  + 2016-64 Buffer overflow rendering SVG with bidirectional content
  + 2016-63 Favicon network connection can persist when page is closed
  + 2016-62 Miscellaneous memory safety hazards (rv:48.0 / rv:45.3)

* Tue Jul 26 2016 Alexey Gladkov <legion@altlinux.ru> 47.0.1-alt1
- New release (47.0.1).

* Fri Jun 10 2016 Alexey Gladkov <legion@altlinux.ru> 47.0-alt1
- New release (47.0).
- Fixed:
  + 2016-61 Network Security Services (NSS) vulnerabilities
  + 2016-60 Java applets bypass CSP protections
  + 2016-59 Information disclosure of disabled plugins through CSS pseudo-classes
  + 2016-58 Entering fullscreen and persistent pointerlock without user permission
  + 2016-57 Incorrect icon displayed on permissions notifications
  + 2016-56 Use-after-free when textures are used in WebGL operations after recycle pool destruction
  + 2016-55 File overwrite and privilege escalation through Mozilla Windows updater
  + 2016-54 Partial same-origin-policy through setting location.host through data URI
  + 2016-53 Out-of-bounds write with WebGL shader
  + 2016-52 Addressbar spoofing though the SELECT element
  + 2016-51 Use-after-free deleting tables from a contenteditable document
  + 2016-50 Buffer overflow parsing HTML5 fragments
  + 2016-49 Miscellaneous memory safety hazards (rv:47.0 / rv:45.2)

* Tue May 31 2016 Alexey Gladkov <legion@altlinux.ru> 46.0.1-alt2
- New release (46.0.1).

* Fri Apr 29 2016 Alexey Gladkov <legion@altlinux.ru> 46.0-alt1
- New release (46.0).
- Fixed:
  + 2016-48 Firefox Health Reports could accept events from untrusted domains
  + 2016-47 Write to invalid HashMap entry through JavaScript.watch()
  + 2016-46 Elevation of privilege with chrome.tabs.update API in web extensions
  + 2016-45 CSP not applied to pages sent with multipart/x-mixed-replace
  + 2016-44 Buffer overflow in libstagefright with CENC offsets
  + 2016-43 Disclosure of user actions through JavaScript with motion and orientation sensors
  + 2016-42 Use-after-free and buffer overflow in Service Workers
  + 2016-41 Content provider permission bypass allows malicious application to access data
  + 2016-40 Privilege escalation through file deletion by Maintenance Service updater
  + 2016-39 Miscellaneous memory safety hazards (rv:46.0 / rv:45.1 / rv:38.8)

* Sat Apr 16 2016 Alexey Gladkov <legion@altlinux.ru> 45.0.2-alt1
- New release (45.0.2).

* Thu Mar 31 2016 Alexey Gladkov <legion@altlinux.ru> 45.0.1-alt2
- Add patch for Gtk 3.20.

* Tue Mar 22 2016 Alexey Gladkov <legion@altlinux.ru> 45.0.1-alt1
- New release (45.0.1).

* Wed Mar 16 2016 Alexey Gladkov <legion@altlinux.ru> 45.0-alt4
- New release (45.0).
- Fixed:
  + 2016-38 Out-of-bounds write with malicious font in Graphite 2
  + 2016-37 Font vulnerabilities in the Graphite 2 library
  + 2016-36 Use-after-free during processing of DER encoded keys in NSS
  + 2016-35 Buffer overflow during ASN.1 decoding in NSS
  + 2016-34 Out-of-bounds read in HTML parser following a failed allocation
  + 2016-33 Use-after-free in GetStaticInstance in WebRTC
  + 2016-32 WebRTC and LibVPX vulnerabilities found through code inspection
  + 2016-31 Memory corruption with malicious NPAPI plugin
  + 2016-30 Buffer overflow in Brotli decompression
  + 2016-29 Same-origin policy violation using performance.getEntries and history navigation with session restore
  + 2016-28 Addressbar spoofing though history navigation and Location protocol property
  + 2016-27 Use-after-free during XML transformations
  + 2016-26 Memory corruption when modifying a file being read by FileReader
  + 2016-25 Use-after-free when using multiple WebRTC data channels
  + 2016-24 Use-after-free in SetBody
  + 2016-23 Use-after-free in HTML5 string parser
  + 2016-22 Service Worker Manager out-of-bounds read in Service Worker Manager
  + 2016-21 Displayed page address can be overridden
  + 2016-20 Memory leak in libstagefright when deleting an array during MP4 processing
  + 2016-19 Linux video memory DOS with Intel drivers
  + 2016-18 CSP reports fail to strip location information for embedded iframe pages
  + 2016-17 Local file overwriting and potential privilege escalation through CSP reports
  + 2016-16 Miscellaneous memory safety hazards (rv:45.0 / rv:38.7)

* Fri Feb 19 2016 Alexey Gladkov <legion@altlinux.ru> 44.0.2-alt4
- Fix gst-plugins-ugly version.

* Tue Feb 16 2016 Alexey Gladkov <legion@altlinux.ru> 44.0.2-alt3
- Use GTK3 again.
- Add RedHat patches.
- Add require gst-plugins-ugly (ALT#30732).
- Fix javascript crash (ALT#31787).
- Fix flash player crash (ALT#31744).

* Mon Feb 15 2016 Alexey Gladkov <legion@altlinux.ru> 44.0.2-alt2
- Rollback to GTK2.

* Fri Feb 12 2016 Alexey Gladkov <legion@altlinux.ru> 44.0.2-alt1
- New release (44.0.2).
- Add symlink to browser-plugins from firefox home directory (ALT#30572)
- Fixed:
  + 2016-13 Same-origin-policy violation using Service Workers with plugins 

* Wed Feb 10 2016 Alexey Gladkov <legion@altlinux.ru> 44.0.1-alt1
- New release (44.0.1).
- Use system cairo.

* Wed Jan 27 2016 Alexey Gladkov <legion@altlinux.ru> 44.0-alt1
- New release (44.0).
- Use GTK3.
- Fixed:
  + 2016-12 Lightweight themes on Firefox for Android do not verify a secure connection
  + 2016-11 Application Reputation service disabled in Firefox 43
  + 2016-10 Unsafe memory manipulation found through code inspection
  + 2016-09 Addressbar spoofing attacks
  + 2016-08 Delay following click events in file download dialog too short on OS X
  + 2016-07 Errors in mp_div and mp_exptmod cryptographic functions in NSS
  + 2016-06 Missing delay following user click events in protocol handler dialog
  + 2016-05 Addressbar spoofing through stored data url shortcuts on Firefox for Android
  + 2016-04 Firefox allows for control characters to be set in cookie names
  + 2016-03 Buffer overflow in WebGL after out of memory allocation
  + 2016-02 Out of Memory crash when parsing GIF format images
  + 2016-01 Miscellaneous memory safety hazards (rv:44.0 / rv:38.6)

* Tue Jan 19 2016 Alexey Gladkov <legion@altlinux.ru> 43.0.4-alt2
- Fix crash in media source (thx: glebfm@).

* Fri Jan 08 2016 Alexey Gladkov <legion@altlinux.ru> 43.0.4-alt1
- New release (43.0.4).
- Fixed:
  + 2015-150 MD5 signatures accepted within TLS 1.2 ServerKeyExchange in server signature 

* Tue Dec 22 2015 Alexey Gladkov <legion@altlinux.ru> 43.0.1-alt1
- New release (43.0.1).
- Fixed:
  + 2015-149 Cross-site reading attack through data and view-source URIs
  + 2015-148 Privilege escalation vulnerabilities in WebExtension APIs
  + 2015-147 Integer underflow and buffer overflow processing MP4 metadata in libstagefright
  + 2015-146 Integer overflow in MP4 playback in 64-bit versions
  + 2015-145 Underflow through code inspection
  + 2015-144 Buffer overflows found through code inspection
  + 2015-143 Linux file chooser crashes on malformed images due to flaws in Jasper library
  + 2015-142 DOS due to malformed frames in HTTP/2
  + 2015-141 Hash in data URI is incorrectly parsed
  + 2015-140 Cross-origin information leak through web workers error events
  + 2015-139 Integer overflow allocating extremely large textures
  + 2015-138 Use-after-free in WebRTC when datachannel is used after being destroyed
  + 2015-137 Firefox allows for control characters to be set in cookies
  + 2015-136 Same-origin policy violation using perfomance.getEntries and history navigation
  + 2015-135 Crash with JavaScript variable assignment with unboxed objects
  + 2015-134 Miscellaneous memory safety hazards (rv:43.0 / rv:38.5)

* Thu Nov 05 2015 Alexey Gladkov <legion@altlinux.ru> 42.0-alt1
- New release (42.0).
- Fixed:
  + 2015-133 NSS and NSPR memory corruption issues
  + 2015-132 Mixed content WebSocket policy bypass through workers
  + 2015-131 Vulnerabilities found through code inspection
  + 2015-130 JavaScript garbage collection crash with Java applet
  + 2015-129 Certain escaped characters in host of Location-header are being treated as non-escaped
  + 2015-128 Memory corruption in libjar through zip files
  + 2015-127 CORS preflight is bypassed when non-standard Content-Type headers are received
  + 2015-126 Crash when accessing HTML tables with accessibility tools on OS X
  + 2015-125 XSS attack through intents on Firefox for Android
  + 2015-124 Android intents can be used on Firefox for Android to open privileged files
  + 2015-123 Buffer overflow during image interactions in canvas
  + 2015-122 Trailing whitespace in IP address hostnames can bypass same-origin policy
  + 2015-121 Disabling scripts in Add-on SDK panels has no effect
  + 2015-120 Reading sensitive profile files through local HTML file on Android
  + 2015-119 Firefox for Android addressbar can be removed after fullscreen mode
  + 2015-118 CSP bypass due to permissive Reader mode whitelist
  + 2015-117 Information disclosure through NTLM authentication
  + 2015-116 Miscellaneous memory safety hazards (rv:42.0 / rv:38.4)

* Tue Oct 20 2015 Alexey Gladkov <legion@altlinux.ru> 41.0.2-alt1
- New release (41.0.2).
- Fixed:
  + 2015-115 Cross-origin restriction bypass using Fetch 

* Sat Sep 26 2015 Alexey Gladkov <legion@altlinux.ru> 41.0-alt1
- New release (41.0).
- Fixed:
  + 2015-114 Information disclosure via the High Resolution Time API
  + 2015-113 Memory safety errors in libGLES in the ANGLE graphics library
  + 2015-112 Vulnerabilities found through code inspection
  + 2015-111 Errors in the handling of CORS preflight request headers
  + 2015-110 Dragging and dropping images exposes final URL after redirects
  + 2015-109 JavaScript immutable property enforcement can be bypassed
  + 2015-108 Scripted proxies can access inner window
  + 2015-107 Out-of-bounds read during 2D canvas display on Linux 16-bit color depth systems
  + 2015-106 Use-after-free while manipulating HTML media content
  + 2015-105 Buffer overflow while decoding WebM video
  + 2015-104 Use-after-free with shared workers and IndexedDB
  + 2015-103 URL spoofing in reader mode
  + 2015-102 Crash when using debugger with SavedStacks in JavaScript
  + 2015-101 Buffer overflow in libvpx while parsing vp9 format video
  + 2015-100 Arbitrary file manipulation by local user through Mozilla updater
  + 2015-99 Site attribute spoofing on Android by pasting URL with unknown scheme
  + 2015-98 Out of bounds read in QCMS library with ICC V4 profile attributes
  + 2015-97 Memory leak in mozTCPSocket to servers
  + 2015-96 Miscellaneous memory safety hazards (rv:41.0 / rv:38.3)
  + 2015-95 Add-on notification bypass through data URLs
  + 2015-94 Use-after-free when resizing canvas element during restyling

* Mon Aug 17 2015 Alexey Gladkov <legion@altlinux.ru> 40.0.2-alt1
- New release (40.0.2).
- Fixed:
  + 2015-92 Use-after-free in XMLHttpRequest with shared workers
  + 2015-91 Mozilla Content Security Policy allows for asterisk wildcards in violation of CSP specification
  + 2015-90 Vulnerabilities found through code inspection
  + 2015-89 Buffer overflows on Libvpx when decoding WebM video
  + 2015-88 Heap overflow in gdk-pixbuf when scaling bitmap images
  + 2015-87 Crash when using shared memory in JavaScript
  + 2015-86 Feed protocol with POST bypasses mixed content protections
  + 2015-85 Out-of-bounds write with Updater and malicious MAR file
  + 2015-84 Arbitrary file overwriting through Mozilla Maintenance Service with hard links
  + 2015-83 Overflow issues in libstagefright
  + 2015-82 Redefinition of non-configurable JavaScript object properties
  + 2015-81 Use-after-free in MediaStream playback
  + 2015-80 Out-of-bounds read with malformed MP3 file
  + 2015-79 Miscellaneous memory safety hazards (rv:40.0 / rv:38.2)

* Mon Aug 10 2015 Alexey Gladkov <legion@altlinux.ru> 39.0.3-alt1
- New release (39.0.3).
- Fixed:
  + 2015-78 Same origin violation and local file stealing via PDF reader
  + 2015-71 NSS incorrectly permits skipping of ServerKeyExchange
  + 2015-70 NSS accepts export-length DHE keys with regular DHE cipher suites
  + 2015-69 Privilege escalation through internal workers
  + 2015-68 OS X crash reports may contain entered key press information
  + 2015-67 Key pinning is ignored when overridable errors are encountered
  + 2015-66 Vulnerabilities found through code inspection
  + 2015-65 Use-after-free in workers while using XMLHttpRequest
  + 2015-64 ECDSA signature validation fails to handle some signatures correctly
  + 2015-63 Use-after-free in Content Policy due to microtask execution error
  + 2015-62 Out-of-bound read while computing an oscillator rendering range in Web Audio
  + 2015-61 Type confusion in Indexed Database Manager
  + 2015-60 Local files or privileged URLs in pages can be opened into new tabs
  + 2015-59 Miscellaneous memory safety hazards (rv:39.0 / rv:31.8 / rv:38.1)

* Sat Jun 13 2015 Alexey Gladkov <legion@altlinux.ru> 38.0.6-alt1
- New release (38.0.6).

* Tue May 19 2015 Alexey Gladkov <legion@altlinux.ru> 38.0.1-alt1
- New release (38.0.1).
- Fixed:
  + 2015-58 Mozilla Windows updater can be run outside of application directory
  + 2015-57 Privilege escalation through IPC channel messages
  + 2015-56 Untrusted site hosting trusted page can intercept webchannel responses
  + 2015-55 Buffer overflow and out-of-bounds read while parsing MP4 video metadata
  + 2015-54 Buffer overflow when parsing compressed XML
  + 2015-53 Use-after-free due to Media Decoder Thread creation during shutdown
  + 2015-52 Sensitive URL encoded information written to Android logcat
  + 2015-51 Use-after-free during text processing with vertical text enabled
  + 2015-50 Out-of-bounds read and write in asm.js validation
  + 2015-49 Referrer policy ignored when links opened by middle-click and context menu
  + 2015-48 Buffer overflow with SVG content and CSS
  + 2015-47 Buffer overflow parsing H.264 video with Linux Gstreamer
  + 2015-46 Miscellaneous memory safety hazards (rv:38.0 / rv:31.7)

* Sun Apr 26 2015 Alexey Gladkov <legion@altlinux.ru> 37.0.2-alt1
- New release (37.0.2).
- Fixed:
  + 2015-45 Memory corruption during failed plugin initialization 

* Mon Apr 06 2015 Alexey Gladkov <legion@altlinux.ru> 37.0.1-alt1
- New release (37.0.1).
- Fixed:
  + 2015-44 Certificate verification bypass through the HTTP/2 Alt-Svc header
  + 2015-43 Loading privileged content through Reader mode
  + 2015-42 Windows can retain access to privileged content on navigation to unprivileged pages
  + 2015-41 PRNG weakness allows for DNS poisoning on Android
  + 2015-40 Same-origin bypass through anchor navigation
  + 2015-39 Use-after-free due to type confusion flaws
  + 2015-38 Memory corruption crashes in Off Main Thread Compositing
  + 2015-37 CORS requests should not follow 30x redirections after preflight
  + 2015-36 Incorrect memory management for simple-type arrays in WebRTC
  + 2015-35 Cursor clickjacking with flash and images
  + 2015-34 Out of bounds read in QCMS library
  + 2015-33 resource:// documents can load privileged pages
  + 2015-32 Add-on lightweight theme installation approval bypassed through MITM attack
  + 2015-31 Use-after-free when using the Fluendo MP3 GStreamer plugin
  + 2015-30 Miscellaneous memory safety hazards (rv:37.0 / rv:31.6)

* Sun Mar 22 2015 Alexey Gladkov <legion@altlinux.ru> 36.0.4-alt1
- New release (36.0.4).
- Fixed:
  + 2015-28 Privilege escalation through SVG navigation
  + 2015-29 Code execution through incorrect JavaScript bounds checking elimination

* Sun Mar 08 2015 Alexey Gladkov <legion@altlinux.ru> 36.0.1-alt1
- New release (36.0.1).
- Fixed:
  + 2015-27 Caja Compiler JavaScript sandbox bypass
  + 2015-26 UI Tour whitelisted sites in background tab can spoof foreground tabs
  + 2015-25 Local files or privileged URLs in pages can be opened into new tabs
  + 2015-24 Reading of local files through manipulation of form autocomplete
  + 2015-23 Use-after-free in Developer Console date with OpenType Sanitiser
  + 2015-22 Crash using DrawTarget in Cairo graphics library
  + 2015-21 Buffer underflow during MP3 playback
  + 2015-20 Buffer overflow during CSS restyling
  + 2015-19 Out-of-bounds read and write while rendering SVG content
  + 2015-18 Double-free when using non-default memory allocators with a zero-length XHR
  + 2015-17 Buffer overflow in libstagefright during MP4 video playback
  + 2015-16 Use-after-free in IndexedDB
  + 2015-15 TLS TURN and STUN connections silently fail to simple TCP connections
  + 2015-14 Malicious WebGL content crash when writing strings
  + 2015-13 Appended period to hostnames can bypass HPKP and HSTS protections
  + 2015-12 Invoking Mozilla updater will load locally stored DLL files
  + 2015-11 Miscellaneous memory safety hazards (rv:36.0 / rv:31.5)

* Wed Jan 28 2015 Alexey Gladkov <legion@altlinux.ru> 35.0.1-alt1
- New release (35.0.1).

* Mon Jan 19 2015 Alexey Gladkov <legion@altlinux.ru> 35.0-alt1
- New release (35.0).
- Fixed:
  + 2015-09 XrayWrapper bypass through DOM objects
  + 2015-08 Delegated OCSP responder certificates failure with id-pkix-ocsp-nocheck extension
  + 2015-07 Gecko Media Plugin sandbox escape
  + 2015-06 Read-after-free in WebRTC
  + 2015-05 Read of uninitialized memory in Web Audio
  + 2015-04 Cookie injection through Proxy Authenticate responses
  + 2015-03 sendBeacon requests lack an Origin header
  + 2015-02 Uninitialized memory use during bitmap rendering
  + 2015-01 Miscellaneous memory safety hazards (rv:35.0 / rv:31.4)

* Thu Dec 18 2014 Alexey Gladkov <legion@altlinux.ru> 34.0.5-alt2
- Enable WebRTC.

* Tue Dec 02 2014 Alexey Gladkov <legion@altlinux.ru> 34.0.5-alt1
- New release (34.0.5).
- Fixed:
  + 2014-91 Privileged access to security wrapped protected objects
  + 2014-90 Apple CoreGraphics framework on OS X 10.10 logging input data to /tmp directory
  + 2014-89 Bad casting from the BasicThebesLayer to BasicContainerLayer
  + 2014-88 Buffer overflow while parsing media content
  + 2014-87 Use-after-free during HTML5 parsing
  + 2014-86 CSP leaks redirect data via violation reports
  + 2014-85 XMLHttpRequest crashes with some input streams
  + 2014-84 XBL bindings accessible via improper CSS declarations
  + 2014-83 Miscellaneous memory safety hazards (rv:34.0 / rv:31.3)

* Mon Nov 17 2014 Alexey Gladkov <legion@altlinux.ru> 33.1.1-alt1
- New release (33.1.1).

* Thu Oct 30 2014 Alexey Gladkov <legion@altlinux.ru> 33.0.2-alt1
- New release (33.0.2).

* Sun Oct 19 2014 Alexey Gladkov <legion@altlinux.ru> 33.0-alt1
- New release (33.0).
- Fixed:
  + MFSA 2014-82 Accessing cross-origin objects via the Alarms API
  + MFSA 2014-81 Inconsistent video sharing within iframe
  + MFSA 2014-80 Key pinning bypasses
  + MFSA 2014-79 Use-after-free interacting with text directionality
  + MFSA 2014-78 Further uninitialized memory use during GIF
  + MFSA 2014-77 Out-of-bounds write with WebM video
  + MFSA 2014-76 Web Audio memory corruption issues with custom waveforms
  + MFSA 2014-75 Buffer overflow during CSS manipulation
  + MFSA 2014-74 Miscellaneous memory safety hazards (rv:33.0 / rv:31.2)

* Wed Sep 24 2014 Alexey Gladkov <legion@altlinux.ru> 32.0.3-alt1
- New release (32.0.3).
- Fixed:
  + MFSA 2014-72 Use-after-free setting text directionality
  + MFSA 2014-71 Profile directory file access through file: protocol
  + MFSA 2014-70 Out-of-bounds read in Web Audio audio timeline
  + MFSA 2014-69 Uninitialized memory use during GIF rendering
  + MFSA 2014-68 Use-after-free during DOM interactions with SVG
  + MFSA 2014-67 Miscellaneous memory safety hazards (rv:32.0 / rv:31.1 / rv:24.8)

* Sun Jul 27 2014 Alexey Gladkov <legion@altlinux.ru> 31.0-alt1
- New release (31.0).
- Fixed:
  + MFSA 2014-66 IFRAME sandbox same-origin access through redirect
  + MFSA 2014-65 Certificate parsing broken by non-standard character encoding
  + MFSA 2014-64 Crash in Skia library when scaling high quality images
  + MFSA 2014-63 Use-after-free while when manipulating certificates in the trusted cache
  + MFSA 2014-62 Exploitable WebGL crash with Cesium JavaScript library
  + MFSA 2014-61 Use-after-free with FireOnStateChange event
  + MFSA 2014-60 Toolbar dialog customization event spoofing
  + MFSA 2014-59 Use-after-free in DirectWrite font handling
  + MFSA 2014-58 Use-after-free in Web Audio due to incorrect control message ordering
  + MFSA 2014-57 Buffer overflow during Web Audio buffering for playback
  + MFSA 2014-56 Miscellaneous memory safety hazards (rv:31.0 / rv:24.7)

* Tue Jul 01 2014 Alexey Gladkov <legion@altlinux.ru> 30.0-alt1
- New release (30.0).
- Built without xulrunner.
- Fixed:
  + MFSA 2014-54 Buffer overflow in Gamepad API
  + MFSA 2014-53 Buffer overflow in Web Audio Speex resampler
  + MFSA 2014-52 Use-after-free with SMIL Animation Controller
  + MFSA 2014-51 Use-after-free in Event Listener Manager
  + MFSA 2014-50 Clickjacking through cursor invisability after Flash interaction
  + MFSA 2014-49 Use-after-free and out of bounds issues found using Address Sanitizer
  + MFSA 2014-48 Miscellaneous memory safety hazards (rv:30.0 / rv:24.6)

* Sun May 11 2014 Alexey Gladkov <legion@altlinux.ru> 29.0.1-alt1
- New release (29.0.1).

* Sat May 10 2014 Alexey Gladkov <legion@altlinux.ru> 29.0-alt1
- New release (29.0).
- Fixed:
  + MFSA 2014-47 Debugger can bypass XrayWrappers with JavaScript
  + MFSA 2014-46 Use-after-free in nsHostResolve
  + MFSA 2014-45 Incorrect IDNA domain name matching for wildcard certificates
  + MFSA 2014-44 Use-after-free in imgLoader while resizing images
  + MFSA 2014-43 Cross-site scripting (XSS) using history navigations
  + MFSA 2014-42 Privilege escalation through Web Notification API
  + MFSA 2014-41 Out-of-bounds write in Cairo
  + MFSA 2014-40 Firefox for Android addressbar suppression
  + MFSA 2014-39 Use-after-free in the Text Track Manager for HTML video
  + MFSA 2014-38 Buffer overflow when using non-XBL object as XBL
  + MFSA 2014-37 Out of bounds read while decoding JPG images
  + MFSA 2014-36 Web Audio memory corruption issues
  + MFSA 2014-35 Privilege escalation through Mozilla Maintenance Service Installer
  + MFSA 2014-34 Miscellaneous memory safety hazards (rv:29.0 / rv:24.5)

* Sat Mar 22 2014 Alexey Gladkov <legion@altlinux.ru> 28.0-alt1
- New release (28.0).
- Fixed:
  + MFSA 2014-32 Out-of-bounds write through TypedArrayObject after neutering
  + MFSA 2014-31 Out-of-bounds read/write through neutering ArrayBuffer objects
  + MFSA 2014-30 Use-after-free in TypeObject
  + MFSA 2014-29 Privilege escalation using WebIDL-implemented APIs
  + MFSA 2014-28 SVG filters information disclosure through feDisplacementMap
  + MFSA 2014-27 Memory corruption in Cairo during PDF font rendering
  + MFSA 2014-26 Information disclosure through polygon rendering in MathML
  + MFSA 2014-25 Firefox OS DeviceStorageFile object vulnerable to relative path escape
  + MFSA 2014-24 Android Crash Reporter open to manipulation
  + MFSA 2014-23 Content Security Policy for data: documents not preserved by session restore
  + MFSA 2014-22 WebGL content injection from one domain to rendering in another
  + MFSA 2014-21 Local file access via Open Link in new tab
  + MFSA 2014-20 onbeforeunload and Javascript navigation DOS
  + MFSA 2014-19 Spoofing attack on WebRTC permission prompt
  + MFSA 2014-18 crypto.generateCRMFRequest does not validate type of key
  + MFSA 2014-17 Out of bounds read during WAV file decoding
  + MFSA 2014-16 Files extracted during updates are not always read only
  + MFSA 2014-15 Miscellaneous memory safety hazards (rv:28.0 / rv:24.4)

* Fri Feb 07 2014 Alexey Gladkov <legion@altlinux.ru> 27.0-alt1
- New release (27.0).
- Fixed:
  + MFSA 2014-13 Inconsistent JavaScript handling of access to Window objects
  + MFSA 2014-12 NSS ticket handling issues
  + MFSA 2014-11 Crash when using web workers with asm.js
  + MFSA 2014-10 Firefox default start page UI content invokable by script
  + MFSA 2014-09 Cross-origin information leak through web workers
  + MFSA 2014-08 Use-after-free with imgRequestProxy and image proccessing
  + MFSA 2014-07 XSLT stylesheets treated as styles in Content Security Policy
  + MFSA 2014-06 Profile path leaks to Android system log
  + MFSA 2014-05 Information disclosure with *FromPoint on iframes
  + MFSA 2014-04 Incorrect use of discarded images by RasterImage
  + MFSA 2014-03 UI selection timeout missing on download prompts
  + MFSA 2014-02 Clone protected content with XBL scopes
  + MFSA 2014-01 Miscellaneous memory safety hazards (rv:27.0 / rv:24.3)

* Mon Dec 23 2013 Alexey Gladkov <legion@altlinux.ru> 26.0-alt1
- New release (26.0).
- Fixed:
  + MFSA 2013-117 Mis-issued ANSSI/DCSSI certificate
  + MFSA 2013-116 JPEG information leak
  + MFSA 2013-115 GetElementIC typed array stubs can be generated outside observed typesets
  + MFSA 2013-114 Use-after-free in synthetic mouse movement
  + MFSA 2013-113 Trust settings for built-in roots ignored during EV certificate validation
  + MFSA 2013-112 Linux clipboard information disclosure though selection paste
  + MFSA 2013-111 Segmentation violation when replacing ordered list elements
  + MFSA 2013-110 Potential overflow in JavaScript binary search algorithms
  + MFSA 2013-109 Use-after-free during Table Editing
  + MFSA 2013-108 Use-after-free in event listeners
  + MFSA 2013-107 Sandbox restrictions not applied to nested object elements
  + MFSA 2013-106 Character encoding cross-origin XSS attack
  + MFSA 2013-105 Application Installation doorhanger persists on navigation
  + MFSA 2013-104 Miscellaneous memory safety hazards (rv:26.0 / rv:24.2)

* Thu Nov 21 2013 Alexey Gladkov <legion@altlinux.ru> 25.0.1-alt1
- New release (25.0.1).
- Fixed:
  + MFSA 2013-103 Miscellaneous Network Security Services (NSS) vulnerabilities

* Sun Nov 03 2013 Alexey Gladkov <legion@altlinux.ru> 25.0-alt1
- New release (25.0).
- Fixed:
  + MFSA 2013-102 Use-after-free in HTML document templates
  + MFSA 2013-101 Memory corruption in workers
  + MFSA 2013-100 Miscellaneous use-after-free issues found through ASAN fuzzing
  + MFSA 2013-99 Security bypass of PDF.js checks using iframes
  + MFSA 2013-98 Use-after-free when updating offline cache
  + MFSA 2013-97 Writing to cycle collected object during image decoding
  + MFSA 2013-96 Improperly initialized memory and overflows in some JavaScript functions
  + MFSA 2013-95 Access violation with XSLT and uninitialized data
  + MFSA 2013-94 Spoofing addressbar though SELECT element
  + MFSA 2013-93 Miscellaneous memory safety hazards (rv:25.0 / rv:24.1 / rv:17.0.10)

* Tue Oct 01 2013 Alexey Gladkov <legion@altlinux.ru> 24.0-alt1
- New release (24.0).
- Add gstreamer support (ALT#29454).
- Fixed:
  + MFSA 2013-92 GC hazard with default compartments and frame chain restoration
  + MFSA 2013-91 User-defined properties on DOM proxies get the wrong "this" object
  + MFSA 2013-90 Memory corruption involving scrolling
  + MFSA 2013-89 Buffer overflow with multi-column, lists, and floats
  + MFSA 2013-88 compartment mismatch re-attaching XBL-backed nodes
  + MFSA 2013-87 Shared object library loading from writable location
  + MFSA 2013-86 WebGL Information disclosure through OS X NVIDIA graphic drivers
  + MFSA 2013-85 Uninitialized data in IonMonkey
  + MFSA 2013-84 Same-origin bypass through symbolic links
  + MFSA 2013-83 Mozilla Updater does not lock MAR file after signature verification
  + MFSA 2013-82 Calling scope for new Javascript objects can lead to memory corruption
  + MFSA 2013-81 Use-after-free with select element
  + MFSA 2013-80 NativeKey continues handling key messages after widget is destroyed
  + MFSA 2013-79 Use-after-free in Animation Manager during stylesheet cloning
  + MFSA 2013-78 Integer overflow in ANGLE library
  + MFSA 2013-77 Improper state in HTML5 Tree Builder with templates
  + MFSA 2013-76 Miscellaneous memory safety hazards (rv:24.0 / rv:17.0.9)

* Mon Aug 12 2013 Alexey Gladkov <legion@altlinux.ru> 23.0-alt1
- New release (23.0).
- Fixed:
  + MFSA 2013-75 Local Java applets may read contents of local file system
  + MFSA 2013-74 Firefox full and stub installer DLL hijacking
  + MFSA 2013-73 Same-origin bypass with web workers and XMLHttpRequest
  + MFSA 2013-72 Wrong principal used for validating URI for some Javascript components
  + MFSA 2013-71 Further Privilege escalation through Mozilla Updater
  + MFSA 2013-70 Bypass of XrayWrappers using XBL Scopes
  + MFSA 2013-69 CRMF requests allow for code execution and XSS attacks
  + MFSA 2013-68 Document URI misrepresentation and masquerading
  + MFSA 2013-67 Crash during WAV audio file decoding
  + MFSA 2013-66 Buffer overflow in Mozilla Maintenance Service and Mozilla Updater
  + MFSA 2013-65 Buffer underflow when generating CRMF requests
  + MFSA 2013-64 Use after free mutating DOM during SetBody
  + MFSA 2013-63 Miscellaneous memory safety hazards (rv:23.0 / rv:17.0.8)

* Wed Jun 26 2013 Alexey Gladkov <legion@altlinux.ru> 22.0-alt1
- New release (22.0).
- Fixed:
  + MFSA 2013-62 Inaccessible updater can lead to local privilege escalation
  + MFSA 2013-61 Homograph domain spoofing in .com, .net and .name
  + MFSA 2013-60 getUserMedia permission dialog incorrectly displays location
  + MFSA 2013-59 XrayWrappers can be bypassed to run user defined methods in a privileged context
  + MFSA 2013-58 X-Frame-Options ignored when using server push with multi-part responses
  + MFSA 2013-57 Sandbox restrictions not applied to nested frame elements
  + MFSA 2013-56 PreserveWrapper has inconsistent behavior
  + MFSA 2013-55 SVG filters can lead to information disclosure
  + MFSA 2013-54 Data in the body of XHR HEAD requests leads to CSRF attacks
  + MFSA 2013-53 Execution of unmapped memory through onreadystatechange event
  + MFSA 2013-52 Arbitrary code execution within Profiler
  + MFSA 2013-51 Privileged content access and execution via XBL
  + MFSA 2013-50 Memory corruption found using Address Sanitizer
  + MFSA 2013-49 Miscellaneous memory safety hazards (rv:22.0 / rv:17.0.7)

* Sat Jun 01 2013 Alexey Gladkov <legion@altlinux.ru> 21.0-alt1
- New release (21.0).
- Fixed:
  + MFSA 2013-48 Memory corruption found using Address Sanitizer
  + MFSA 2013-47 Uninitialized functions in DOMSVGZoomEvent
  + MFSA 2013-46 Use-after-free with video and onresize event
  + MFSA 2013-45 Mozilla Updater fails to update some Windows Registry entries
  + MFSA 2013-44 Local privilege escalation through Mozilla Maintenance Service
  + MFSA 2013-43 File input control has access to full path
  + MFSA 2013-42 Privileged access for content level constructor
  + MFSA 2013-41 Miscellaneous memory safety hazards (rv:21.0 / rv:17.0.6)

* Wed Apr 10 2013 Alexey Gladkov <legion@altlinux.ru> 20.0-alt1
- New release (20.0).
- Fixed:
  + MFSA 2013-40 Out-of-bounds array read in CERT_DecodeCertPackage
  + MFSA 2013-39 Memory corruption while rendering grayscale PNG images
  + MFSA 2013-38 Cross-site scripting (XSS) using timed history navigations
  + MFSA 2013-37 Bypass of tab-modal dialog origin disclosure
  + MFSA 2013-36 Bypass of SOW protections allows cloning of protected nodes
  + MFSA 2013-35 WebGL crash with Mesa graphics driver on Linux
  + MFSA 2013-34 Privilege escalation through Mozilla Updater
  + MFSA 2013-33 World read and write access to app_tmp directory on Android
  + MFSA 2013-32 Privilege escalation through Mozilla Maintenance Service
  + MFSA 2013-31 Out-of-bounds write in Cairo library
  + MFSA 2013-30 Miscellaneous memory safety hazards (rv:20.0 / rv:17.0.5)

* Sat Mar 09 2013 Alexey Gladkov <legion@altlinux.ru> 19.0.2-alt1
- New release (19.0.2).
- Fixed:
  + MFSA 2013-29 Use-after-free in HTML Editor

* Fri Mar 01 2013 Alexey Gladkov <legion@altlinux.ru> 19.0.1-alt1
- New release (19.0.1).
- Fixed:
  + MFSA 2013-28 Use-after-free, out of bounds read, and buffer overflow issues found using Address Sanitizer
  + MFSA 2013-27 Phishing on HTTPS connection through malicious proxy
  + MFSA 2013-26 Use-after-free in nsImageLoadingContent
  + MFSA 2013-25 Privacy leak in JavaScript Workers
  + MFSA 2013-24 Web content bypass of COW and SOW security wrappers
  + MFSA 2013-23 Wrapped WebIDL objects can be wrapped again
  + MFSA 2013-22 Out-of-bounds read in image rendering
  + MFSA 2013-21 Miscellaneous memory safety hazards (rv:19.0 / rv:17.0.3)

* Sun Feb 10 2013 Alexey Gladkov <legion@altlinux.ru> 18.0.2-alt1
- New release (18.0.2).

* Mon Jan 28 2013 Alexey Gladkov <legion@altlinux.ru> 18.0.1-alt1
- New release (18.0.1).

* Thu Jan 17 2013 Alexey Gladkov <legion@altlinux.ru> 18.0-alt1
- New release (18.0).
- Fixed:
  + MFSA 2013-20 Mis-issued TURKTRUST certificates
  + MFSA 2013-19 Use-after-free in Javascript Proxy objects
  + MFSA 2013-18 Use-after-free in Vibrate
  + MFSA 2013-17 Use-after-free in ListenerManager
  + MFSA 2013-16 Use-after-free in serializeToStream
  + MFSA 2013-15 Privilege escalation through plugin objects
  + MFSA 2013-14 Chrome Object Wrapper (COW) bypass through changing prototype
  + MFSA 2013-13 Memory corruption in XBL with XML bindings containing SVG
  + MFSA 2013-12 Buffer overflow in Javascript string concatenation
  + MFSA 2013-11 Address space layout leaked in XBL objects
  + MFSA 2013-10 Event manipulation in plugin handler to bypass same-origin policy
  + MFSA 2013-09 Compartment mismatch with quickstubs returned values
  + MFSA 2013-08 AutoWrapperChanger fails to keep objects alive during garbage collection
  + MFSA 2013-07 Crash due to handling of SSL on threads
  + MFSA 2013-06 Touch events are shared across iframes
  + MFSA 2013-05 Use-after-free when displaying table with many columns and column groups
  + MFSA 2013-04 URL spoofing in addressbar during page loads
  + MFSA 2013-03 Buffer Overflow in Canvas
  + MFSA 2013-02 Use-after-free and buffer overflow issues found using Address Sanitizer
  + MFSA 2013-01 Miscellaneous memory safety hazards (rv:18.0/ rv:10.0.12 / rv:17.0.2)
  + MFSA 2012-98 Firefox installer DLL hijacking

* Wed Dec 05 2012 Alexey Gladkov <legion@altlinux.ru> 17.0.1-alt1
- New release (17.0.1).

* Wed Nov 21 2012 Alexey Gladkov <legion@altlinux.ru> 17.0-alt1
- New release (17.0).
- Fixed:
  + MFSA 2012-106 Use-after-free, buffer overflow, and memory corruption issues found using Address Sanitizer
  + MFSA 2012-105 Use-after-free and buffer overflow issues found using Address Sanitizer
  + MFSA 2012-104 CSS and HTML injection through Style Inspector
  + MFSA 2012-103 Frames can shadow top.location
  + MFSA 2012-102 Script entered into Developer Toolbar runs with chrome privileges
  + MFSA 2012-101 Improper character decoding in HZ-GB-2312 charset
  + MFSA 2012-100 Improper security filtering for cross-origin wrappers
  + MFSA 2012-99 XrayWrappers exposes chrome-only properties when not in chrome compartment
  + MFSA 2012-98 Firefox installer DLL hijacking
  + MFSA 2012-97 XMLHttpRequest inherits incorrect principal within sandbox
  + MFSA 2012-96 Memory corruption in str_unescape
  + MFSA 2012-95 Javascript: URLs run in privileged context on New Tab page
  + MFSA 2012-94 Crash when combining SVG text on path with CSS
  + MFSA 2012-93 evalInSanbox location context incorrectly applied
  + MFSA 2012-92 Buffer overflow while rendering GIF images
  + MFSA 2012-91 Miscellaneous memory safety hazards (rv:17.0/ rv:10.0.11)

* Thu Nov 01 2012 Alexey Gladkov <legion@altlinux.ru> 16.0.2-alt1
- New release (16.0.2).
- Fixed:
  + MFSA 2012-90 Fixes for Location object issues

* Mon Oct 22 2012 Alexey Gladkov <legion@altlinux.ru> 16.0.1-alt1
- New release (16.0.1).
- Fixed:
  + MFSA 2012-89 defaultValue security checks not applied
  + MFSA 2012-88 Miscellaneous memory safety hazards (rv:16.0.1)
  + MFSA 2012-87 Use-after-free in the IME State Manager
  + MFSA 2012-86 Heap memory corruption issues found using Address Sanitizer
  + MFSA 2012-85 Use-after-free, buffer overflow, and out of bounds read issues found using Address Sanitizer
  + MFSA 2012-84 Spoofing and script injection through location.hash
  + MFSA 2012-83 Chrome Object Wrapper (COW) does not disallow acces to privileged functions or properties
  + MFSA 2012-82 top object and location property accessible by plugins
  + MFSA 2012-81 GetProperty function can bypass security checks
  + MFSA 2012-80 Crash with invalid cast when using instanceof operator
  + MFSA 2012-79 DOS and crash with full screen and history navigation
  + MFSA 2012-78 Reader Mode pages have chrome privileges
  + MFSA 2012-77 Some DOMWindowUtils methods bypass security checks
  + MFSA 2012-76 Continued access to initial origin after setting document.domain
  + MFSA 2012-75 select element persistance allows for attacks
  + MFSA 2012-74 Miscellaneous memory safety hazards (rv:16.0/ rv:10.0.8)

* Wed Aug 29 2012 Alexey Gladkov <legion@altlinux.ru> 15.0-alt1
- New release (15.0).
- Fixed:
  + MFSA 2012-72 Web console eval capable of executing chrome-privileged code
  + MFSA 2012-71 Insecure use of __android_log_print
  + MFSA 2012-70 Location object security checks bypassed by chrome code
  + MFSA 2012-69 Incorrect site SSL certificate data display
  + MFSA 2012-68 DOMParser loads linked resources in extensions when parsing text/html
  + MFSA 2012-67 Installer will launch incorrect executable following new installation
  + MFSA 2012-66 HTTPMonitor extension allows for remote debugging without explicit activation
  + MFSA 2012-65 Out-of-bounds read in format-number in XSLT
  + MFSA 2012-64 Graphite 2 memory corruption
  + MFSA 2012-63 SVG buffer overflow and use-after-free issues
  + MFSA 2012-62 WebGL use-after-free and memory corruption
  + MFSA 2012-61 Memory corruption with bitmap format images with negative height
  + MFSA 2012-60 Escalation of privilege through about:newtab
  + MFSA 2012-59 Location object can be shadowed using Object.defineProperty
  + MFSA 2012-58 Use-after-free issues found using Address Sanitizer
  + MFSA 2012-57 Miscellaneous memory safety hazards (rv:15.0/ rv:10.0.7)

* Sun Jul 29 2012 Alexey Gladkov <legion@altlinux.ru> 14.0.1-alt1
- New release (14.0.1).
- Fixed:
  + MFSA 2012-56 Code execution through javascript: URLs
  + MFSA 2012-55 feed: URLs with an innerURI inherit security context of page
  + MFSA 2012-53 Content Security Policy 1.0 implementation errors cause data leakage
  + MFSA 2012-52 JSDependentString::undepend string conversion results in memory corruption
  + MFSA 2012-51 X-Frame-Options header ignored when duplicated
  + MFSA 2012-50 Out of bounds read in QCMS
  + MFSA 2012-49 Same-compartment Security Wrappers can be bypassed
  + MFSA 2012-48 use-after-free in nsGlobalWindow::PageHidden
  + MFSA 2012-47 Improper filtering of javascript in HTML feed-view
  + MFSA 2012-46 XSS through data: URLs
  + MFSA 2012-45 Spoofing issue with location
  + MFSA 2012-44 Gecko memory corruption
  + MFSA 2012-43 Incorrect URL displayed in addressbar through drag and drop
  + MFSA 2012-42 Miscellaneous memory safety hazards (rv:14.0/ rv:10.0.6)

* Sun Jul 01 2012 Alexey Gladkov <legion@altlinux.ru> 13.0.1-alt1
- New release (13.0.1).
- Fixed:
  + MFSA 2012-40 Buffer overflow and use-after-free issues found using Address Sanitizer
  + MFSA 2012-39 NSS parsing errors with zero length items
  + MFSA 2012-38 Use-after-free while replacing/inserting a node in a document
  + MFSA 2012-37 Information disclosure though Windows file shares and shortcut files
  + MFSA 2012-36 Content Security Policy inline-script bypass
  + MFSA 2012-35 Privilege escalation through Mozilla Updater and Windows Updater Service
  + MFSA 2012-34 Miscellaneous memory safety hazards

* Tue May 08 2012 Alexey Gladkov <legion@altlinux.ru> 12.0-alt1
- New release (12.0).
- Fixed:
  + MFSA 2012-33 Potential site identity spoofing when loading RSS and Atom feeds
  + MFSA 2012-32 HTTP Redirections and remote content can be read by javascript errors
  + MFSA 2012-31 Off-by-one error in OpenType Sanitizer
  + MFSA 2012-30 Crash with WebGL content using textImage2D
  + MFSA 2012-29 Potential XSS through ISO-2022-KR/ISO-2022-CN decoding issues
  + MFSA 2012-28 Ambiguous IPv6 in Origin headers may bypass webserver access restrictions
  + MFSA 2012-27 Page load short-circuit can lead to XSS
  + MFSA 2012-26 WebGL.drawElements may read illegal video memory due to FindMaxUshortElement error
  + MFSA 2012-25 Potential memory corruption during font rendering using cairo-dwrite
  + MFSA 2012-24 Potential XSS via multibyte content processing errors
  + MFSA 2012-23 Invalid frees causes heap corruption in gfxImageSurface
  + MFSA 2012-22 use-after-free in IDBKeyRange
  + MFSA 2012-21 Multiple security flaws fixed in FreeType v2.4.9
  + MFSA 2012-20 Miscellaneous memory safety hazards (rv:12.0/ rv:10.0.4)

* Thu Apr 19 2012 Alexey Gladkov <legion@altlinux.ru> 11.0-alt1
- New release (11.0).
- Fixed:
  + MFSA 2012-19 Miscellaneous memory safety hazards (rv:11.0/ rv:10.0.3 / rv:1.9.2.28)
  + MFSA 2012-18 window.fullScreen writeable by untrusted content
  + MFSA 2012-17 Crash when accessing keyframe cssText after dynamic modification
  + MFSA 2012-16 Escalation of privilege with Javascript: URL as home page
  + MFSA 2012-15 XSS with multiple Content Security Policy headers
  + MFSA 2012-14 SVG issues found with Address Sanitizer
  + MFSA 2012-13 XSS with Drag and Drop and Javascript: URL
  + MFSA 2012-12 Use-after-free in shlwapi.dll

* Tue Feb 21 2012 Alexey Gladkov <legion@altlinux.ru> 10.0.2-alt1
- New release (10.0.2).
- Fixed:
  + MFSA 2012-11 libpng integer overflow
  + MFSA 2012-10 use after free in nsXBLDocumentInfo::ReadPrototypeBindings
  + MFSA 2012-09 Firefox Recovery Key.html is saved with unsafe permission
  + MFSA 2012-08 Crash with malformed embedded XSLT stylesheets
  + MFSA 2012-07 Potential Memory Corruption When Decoding Ogg Vorbis files
  + MFSA 2012-06 Uninitialized memory appended when encoding icon images may cause information disclosure
  + MFSA 2012-05 Frame scripts calling into untrusted objects bypass security checks
  + MFSA 2012-04 Child nodes from nsDOMAttribute still accessible after removal of nodes
  + MFSA 2012-03 <iframe> element exposed across domains via name attribute
  + MFSA 2012-01 Miscellaneous memory safety hazards (rv:10.0/ rv:1.9.2.26)

* Mon Jan 09 2012 Alexey Gladkov <legion@altlinux.ru> 9.0.1-alt1
- New release (9.0.1).
- Check default browser (ALT#26195).
- Change location for noarch extensions (ALT#26702).
- Add translation for summary and description (ALT#22789).
- Fixed:
  + MFSA 2011-58 Crash scaling <video> to extreme sizes
  + MFSA 2011-57 Crash when plugin removes itself on Mac OS X
  + MFSA 2011-56 Key detection without JavaScript via SVG animation
  + MFSA 2011-55 nsSVGValue out-of-bounds access
  + MFSA 2011-54 Potentially exploitable crash in the YARR regular expression library
  + MFSA 2011-53 Miscellaneous memory safety hazards (rv:9.0)

* Mon Nov 14 2011 Alexey Gladkov <legion@altlinux.ru> 8.0-alt1
- New release (8.0).
- Fixed:
  + MFSA 2011-52 Code execution via NoWaiverWrapper
  + MFSA 2011-51 Cross-origin image theft on Mac with integrated Intel GPU
  + MFSA 2011-50 Cross-origin data theft using canvas and Windows D2D
  + MFSA 2011-49 Memory corruption while profiling using Firebug
  + MFSA 2011-48 Miscellaneous memory safety hazards (rv:8.0)
  + MFSA 2011-47 Potential XSS against sites using Shift-JIS

* Wed Oct 19 2011 Alexey Gladkov <legion@altlinux.ru> 7.0.1-alt2
- Drop depends for extensions.

* Thu Oct 06 2011 Alexey Gladkov <legion@altlinux.ru> 7.0.1-alt1
- New release (7.0.1).
- Fixed:
  + MFSA 2011-45 Inferring Keystrokes from motion data
  + MFSA 2011-44 Use after free reading OGG headers
  + MFSA 2011-43 loadSubScript unwraps XPCNativeWrapper scope parameter
  + MFSA 2011-42 Potentially exploitable crash in the YARR regular expression library
  + MFSA 2011-41 Potentially exploitable WebGL crashes
  + MFSA 2011-40 Code installation through holding down Enter
  + MFSA 2011-39 Defense against multiple Location headers due to CRLF Injection
  + MFSA 2011-36 Miscellaneous memory safety hazards (rv:7.0 / rv:1.9.2.23)

* Tue Sep 06 2011 Alexey Gladkov <legion@altlinux.ru> 6.0.2-alt1
- New release (6.0.2).

* Tue Sep 06 2011 Alexey Gladkov <legion@altlinux.ru> 6.0.1-alt1
- New release (6.0.1).
- Fixed:
  + MFSA 2011-34 Protection against fraudulent DigiNotar certificates

* Mon Aug 22 2011 Alexey Gladkov <legion@altlinux.ru> 6.0-alt1
- New release (6.0).
- Add Conflict to firefox-settings-desktop (ALT#25473).
- Fixed:
  + MFSA 2011-29 Security issues addressed in Firefox6.

* Wed Jul 13 2011 Alexey Gladkov <legion@altlinux.ru> 5.0.1-alt1
- New release (5.0.1).
- Fixed:
  + MFSA 2011-28 Non-whitelisted site can trigger xpinstall
  + MFSA 2011-27 XSS encoding hazard with inline SVG
  + MFSA 2011-26 Multiple WebGL crashes
  + MFSA 2011-25 Stealing of cross-domain images using WebGL textures
  + MFSA 2011-22 Integer overflow and arbitrary code execution in Array.reduceRight()
  + MFSA 2011-21 Memory corruption due to multipart/x-mixed-replace images
  + MFSA 2011-20 Use-after-free vulnerability when viewing XUL document with script disabled
  + MFSA 2011-19 Miscellaneous memory safety hazards (rv:3.0/1.9.2.18)

* Mon May 02 2011 Alexey Gladkov <legion@altlinux.ru> 4.0.1-alt1
- New release (4.0.1).
- Update desktop file (ALT#25530).
- Fixed:
  + MFSA 2011-18 XSLT generate-id() function heap address leak
  + MFSA 2011-17 WebGLES vulnerabilities
  + MFSA 2011-12 Miscellaneous memory safety hazards (rv:2.0.1/ 1.9.2.17/ 1.9.1.19)

* Fri Apr 22 2011 Alexey Gladkov <legion@altlinux.ru> 4.0-alt3
- Set some settings in Firefox to default values (ALT#22148).

* Tue Apr 19 2011 Alexey Gladkov <legion@altlinux.ru> 4.0-alt2
- Fix plugins path.
- Fix alternatives for %_bindir/xbrowser.

* Fri Apr 01 2011 Alexey Gladkov <legion@altlinux.ru> 4.0-alt1
- New release (4.0).
- Remove alternatives for configuration.

* Tue Mar 08 2011 Alexey Gladkov <legion@altlinux.ru> 3.6.15-alt1.20110308
- New release (3.6.15).
- Fixed:
  + MFSA 2011-10 CSRF risk with plugins and 307 redirects
  + MFSA 2011-09 Crash caused by corrupted JPEG image
  + MFSA 2011-08 ParanoidFragmentSink allows javascript: URLs in chrome documents
  + MFSA 2011-07 Memory corruption during text run construction (Windows)
  + MFSA 2011-06 Use-after-free error using Web Workers
  + MFSA 2011-05 Buffer overflow in JavaScript atom map
  + MFSA 2011-04 Buffer overflow in JavaScript upvarMap
  + MFSA 2011-03 Use-after-free error in JSON.stringify
  + MFSA 2011-02 Recursive eval call causes confirm dialogs to evaluate to true
  + MFSA 2011-01 Miscellaneous memory safety hazards (rv:1.9.2.14/ 1.9.1.17)

* Wed Dec 22 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.13-alt1.20101222
- New release (3.6.13).
- Fixed:
  + MFSA 2010-84 XSS hazard in multiple character encodings
  + MFSA 2010-83 Location bar SSL spoofing using network error page
  + MFSA 2010-82 Incomplete fix for CVE-2010-0179
  + MFSA 2010-81 Integer overflow vulnerability in NewIdArray
  + MFSA 2010-80 Use-after-free error with nsDOMAttribute MutationObserver
  + MFSA 2010-79 Java security bypass from LiveConnect loaded via data: URL meta refresh
  + MFSA 2010-78 Add support for OTS font sanitizer
  + MFSA 2010-77 Crash and remote code execution using HTML tags inside a XUL tree
  + MFSA 2010-76 Chrome privilege escalation with window.open and <isindex> element
  + MFSA 2010-75 Buffer overflow while line breaking after document.write with long string
  + MFSA 2010-74 Miscellaneous memory safety hazards (rv:1.9.2.13/ 1.9.1.16)

* Sun Nov 14 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.13-alt1.20101110
- New release (3.6.12).
- Fixed:
  + MFSA 2010-73 Heap buffer overflow mixing document.write and DOM insertion

* Tue Oct 26 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.12-alt1.20101025
- New release (3.6.11).
- Fixed:
  + MFSA 2010-72 Insecure Diffie-Hellman key exchange
  + MFSA 2010-71 Unsafe library loading vulnerabilities
  + MFSA 2010-70 SSL wildcard certificate matching IP addresses
  + MFSA 2010-69 Cross-site information disclosure via modal calls
  + MFSA 2010-68 XSS in gopher parser when parsing hrefs
  + MFSA 2010-67 Dangling pointer vulnerability in LookupGetterOrSetter
  + MFSA 2010-66 Use-after-free error in nsBarProp
  + MFSA 2010-65 Buffer overflow and memory corruption using document.write
  + MFSA 2010-64 Miscellaneous memory safety hazards (rv:1.9.2.11/ 1.9.1.14)

* Tue Sep 21 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.11-alt1.20100920
- New release (3.6.10).

* Sun Sep 12 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.10-alt1.20100909
- New release (3.6.9).
- Fixed:
  + MFSA 2010-63 Information leak via XMLHttpRequest statusText
  + MFSA 2010-62 Copy-and-paste or drag-and-drop into designMode document allows XSS
  + MFSA 2010-61 UTF-7 XSS by overriding document charset using <object> type attribute
  + MFSA 2010-59 SJOW creates scope chains ending in outer object
  + MFSA 2010-58 Crash on Mac using fuzzed font in data: URL
  + MFSA 2010-57 Crash and remote code execution in normalizeDocument
  + MFSA 2010-56 Dangling pointer vulnerability in nsTreeContentView
  + MFSA 2010-55 XUL tree removal crash and remote code execution
  + MFSA 2010-54 Dangling pointer vulnerability in nsTreeSelection
  + MFSA 2010-53 Heap buffer overflow in nsTextFrameUtils::TransformText
  + MFSA 2010-52 Windows XP DLL loading vulnerability
  + MFSA 2010-51 Dangling pointer vulnerability using DOM plugin array
  + MFSA 2010-50 Frameset integer overflow vulnerability
  + MFSA 2010-49 Miscellaneous memory safety hazards (rv:1.9.2.9/ 1.9.1.12)

* Thu Jul 29 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.9-alt1.20100725
- New release (3.6.8).
- Fixed:
  + MFSA 2010-48 Dangling pointer crash regression from plugin parameter array fix
  + MFSA 2010-47 Cross-origin data leakage from script filename in error messages
  + MFSA 2010-46 Cross-domain data theft using CSS
  + MFSA 2010-45 Multiple location bar spoofing vulnerabilities
  + MFSA 2010-44 Characters mapped to U+FFFD in 8 bit encodings cause subsequent character to vanish
  + MFSA 2010-43 Same-origin bypass using canvas context
  + MFSA 2010-42 Cross-origin data disclosure via Web Workers and importScripts
  + MFSA 2010-41 Remote code execution using malformed PNG image
  + MFSA 2010-40 nsTreeSelection dangling pointer remote code execution vulnerability
  + MFSA 2010-39 nsCSSValue::Array index integer overflow
  + MFSA 2010-38 Arbitrary code execution using SJOW and fast native function
  + MFSA 2010-37 Plugin parameter EnsureCachedAttrParamArrays remote code execution vulnerability
  + MFSA 2010-36 Use-after-free error in NodeIterator
  + MFSA 2010-35 DOM attribute cloning remote code execution vulnerability
  + MFSA 2010-34 Miscellaneous memory safety hazards (rv:1.9.2.7/ 1.9.1.11)

* Sun Jun 27 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.6-alt1.20100626
- New release (3.6.6).
- Fixed:
  + MFSA 2010-33 User tracking across sites using Math.random()
  + MFSA 2010-32 Content-Disposition: attachment ignored if Content-Type: multipart also present
  + MFSA 2010-31 focus() behavior can be used to inject or steal keystrokes
  + MFSA 2010-30 Integer Overflow in XSLT Node Sorting
  + MFSA 2010-29 Heap buffer overflow in nsGenericDOMDataNode::SetTextInternal
  + MFSA 2010-28 Freed object reuse across plugin instances
  + MFSA 2010-26 Crashes with evidence of memory corruption (rv:1.9.2.4/ 1.9.1.10)

* Mon Apr 05 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.3-alt1.20100404
- New release (3.6.3).
- Fixed:
  + MFSA 2009-25 Re-use of freed object due to scope confusion

* Mon Mar 29 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.2-alt1.20100328
- New release (3.6.2).
- Fix for Transport Layer Security (ALT#22994).
- Fix addons search (ALT#22878).
- Fix release notes (ALT#22883).
- Fixed:
  + MFSA 2010-15 Asynchronous Auth Prompt attaches to wrong window
  + MFSA 2010-14 Browser chrome defacement via cached XUL stylesheets
  + MFSA 2010-13 Content policy bypass with image preloading
  + MFSA 2010-12 XSS using addEventListener and setTimeout on a wrapped object
  + MFSA 2010-11 Crashes with evidence of memory corruption (rv:1.9.2.2/ 1.9.1.8/ 1.9.0.18)
  + MFSA 2010-10 XSS via plugins and unprotected Location object
  + MFSA 2010-09 Deleted frame reuse in multipart/x-mixed-replace image
  + MFSA 2010-08 WOFF heap corruption due to integer overflow

* Fri Jan 22 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.0-alt1
- New release (3.6.0).
- Fix process name (ALT#22731).

* Thu Jan 07 2010 Alexey Gladkov <legion@altlinux.ru> 3.6.0-alt0.20100113
- New snapshot (3.6.0 20100113).

* Mon Nov 24 2009 Alexey Gladkov <legion@altlinux.ru> 3.6.0-alt0.20091124
- New major branch (3.6.0 b4pre).

* Sun Oct 11 2009 Alexey Gladkov <legion@altlinux.ru> 3.5.3-alt0.20091010
- New snapshot (3.5.3 20091010).
- KDE: Update patches (ALT#21509).

* Mon Sep 28 2009 Alexey Gladkov <legion@altlinux.ru> 3.5.3-alt0.20090918.1
- Rebuild with new browser-plugins-npapi.

* Sun Sep 20 2009 Alexey Gladkov <legion@altlinux.ru> 3.5.3-alt0.20090918
- New snapshot (3.5.3 20090918).
- Set firefox as default KDE/KDE4 browser (ALT#21509).
- Update desktop file (ALT#21510).
- Update requires (ALT#21533).

* Tue Sep 01 2009 Alexey Gladkov <legion@altlinux.ru> 3.5.3-alt0.20090831
- New snapshot (3.5.3 20090831).

* Fri Jul 17 2009 Alexey Gladkov <legion@altlinux.ru> 3.5.1-alt1
- New release (3.5.1).

* Wed Jul 01 2009 Alexey Gladkov <legion@altlinux.ru> 3.5-alt2
- New release (3.5).

* Thu Jun 04 2009 Alexey Gladkov <legion@altlinux.ru> 3.5-alt1.20090601
- New snapshot (3.5 20090601).

* Wed Apr 24 2009 Alexey Gladkov <legion@altlinux.ru> 3.5-alt1.20090424
- New snapshot (3.5 20090424).

* Sun Jan 18 2009 Alexey Gladkov <legion@altlinux.ru> 3.1-alt1.20090312
- New snapshot (3.1 20090312).

* Tue Nov 18 2008 Alexey Gladkov <legion@altlinux.ru> 3.0.4-alt1
- New release (3.0.4).
- Fixed:
  + MFSA 2008-58 Parsing error in E4X default namespace
  + MFSA 2008-57 -moz-binding property bypasses security checks on codebase principals
  + MFSA 2008-56 nsXMLHttpRequest::NotifyEventListeners() same-origin violation
  + MFSA 2008-55 Crash and remote code execution in nsFrameManager
  + MFSA 2008-54 Buffer overflow in http-index-format parser
  + MFSA 2008-53 XSS and JavaScript privilege escalation via session restore
  + MFSA 2008-52 Crashes with evidence of memory corruption (rv:1.9.0.4/1.8.1.18)
  + MFSA 2008-51 file: URIs inherit chrome privileges when opened from chrome
  + MFSA 2008-47 Information stealing via local shortcut files

* Wed Oct 08 2008 Alexey Gladkov <legion@altlinux.ru> 3.0.3-alt1
- New release (3.0.3).
- Firefox set itself as default browser correctly (ALT#17384).
- Reload new plugins.
- Fixed:
  + MFSA 2008-44 resource: traversal vulnerabilities
  + MFSA 2008-43 BOM characters stripped from JavaScript before execution
  + MFSA 2008-42 Crashes with evidence of memory corruption (rv:1.9.0.2/1.8.1.17)
  + MFSA 2008-41 Privilege escalation via XPCnativeWrapper pollution
  + MFSA 2008-40 Forced mouse drag

* Tue Sep 09 2008 Alexey Gladkov <legion@altlinux.ru> 3.0.1-alt2
- New bugfix build.
- Update desktop file (ALT#10558).

* Fri Jul 18 2008 Alexey Gladkov <legion@altlinux.ru> 3.0.1-alt1
- New version (3.0.1).
- Fixed:
  + MFSA 2008-36 Crash with malformed GIF file on Mac OS X
  + MFSA 2008-35 Command-line URLs launch multiple tabs when Firefox not running
  + MFSA 2008-34 Remote code execution by overflowing CSS reference counter

* Sun Jul 13 2008 Alexey Gladkov <legion@altlinux.ru> 3.0-alt2.20080704
- New bugfix build.
- Add searchplugins: bugzilla@altlinux, wikipedia-ru, yandex.
- Remove RPATH.

* Fri Jul 04 2008 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20080704
- New cvs snapshot 3.0 (20080704).

* Sat May 31 2008 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20080530
- New cvs snapshot 20080530.

* Tue May 20 2008 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20080519
- New cvs snapshot (3.0 rc1).

* Sun Feb 03 2008 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.b3pre
- New cvs snapshot.

* Thu Dec 20 2007 Alexey Gladkov <legion@altlinux.ru> 3.0.b2-alt1
- New major beta version 3.0.b2

* Wed Nov 28 2007 Alexey Gladkov <legion@altlinux.ru> 3.0.b1-alt1
- New major beta version 3.0.b1

* Sun Feb 25 2007 Alexey Gladkov <legion@altlinux.ru> 2.0.0.2-alt1
- New bugfix version 2.0.0.2
- Remove version from requires in *.pc.
- Fixed:
    + MFSA 2007-07  Embedded nulls in location.hostname confuse same-domain checks
    + MFSA 2007-06 Mozilla Network Security Services (NSS) SSLv2 buffer overflow
    + MFSA 2007-05 XSS and local file access by opening blocked popups
    + MFSA 2007-04 Spoofing using custom cursor and CSS3 hotspot
    + MFSA 2007-03 Information disclosure through cache collisions
    + MFSA 2007-02 Improvements to help protect against Cross-Site Scripting attacks
    + MFSA 2007-01 Crashes with evidence of memory corruption (rv:1.8.0.10/1.8.1.2)

* Sun Jan 28 2007 Alexey Gladkov <legion@altlinux.ru> 2.0.0.1-alt1
- New minor version 2.0.0.1
- Fixed:
    + MFSA 2006-76  XSS using outer window's Function object
    + MFSA 2006-75 RSS Feed-preview referrer leak
    + MFSA 2006-73 Mozilla SVG Processing Remote Code Execution
    + MFSA 2006-72 XSS by setting img.src to javascript: URI
    + MFSA 2006-71 LiveConnect crash finalizing JS objects
    + MFSA 2006-70 Privilege escalation using watch point
    + MFSA 2006-69 CSS cursor image buffer overflow (Windows only)
    + MFSA 2006-68 Crashes with evidence of memory corruption (rv:1.8.0.9/1.8.1.1)

* Thu Nov 23 2006 Alexey Gladkov <legion@altlinux.ru> 2.0-alt2
- Add %%pre script.
- Remove version specific paths.

* Sat Oct 28 2006 Alexey Gladkov <legion@altlinux.ru> 2.0-alt1
- New major version 2.0 .
- Don't build libxul.
- Add support for printing via Pango.
- Change printer paper size at A4.
- Check compatibility disabled.
- Patch disabling OS_TEST autoguessing for %%ix86 builds on x86_64 host.

* Fri Sep 15 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.7-alt1
- New version 1.5.0.7 .
- Fixed:
    + MFSA 2006-64  Crashes with evidence of memory corruption (rv:1.8.0.7)
    + MFSA 2006-62 Popup-blocker cross-site scripting (XSS)
    + MFSA 2006-61 Frame spoofing using document.open()
    + MFSA 2006-60 RSA Signature Forgery
    + MFSA 2006-59 Concurrency-related vulnerability
    + MFSA 2006-58 Auto-Update compromise through DNS and SSL spoofing
    + MFSA 2006-57 JavaScript Regular Expression Heap Corruption

* Wed Aug 30 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.6-alt4
- Add libgtkembedmoz.so, firefox-gtkembedmoz.pc .
- Update BuildRequires.

* Wed Aug 16 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.6-alt3
- bugfix build.
- Patch to enable intl.locale.matchOS was removed.
- Added default download directory.

* Wed Aug 09 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.6-alt2
- bugfix build.
- Added patch to handle #9863 (history #4352).

* Sat Aug 05 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.6-alt1
- New version 1.5.0.6 . 
- Fixed:
    + Fixed an issue with playing Windows Media content
    + MFSA 2006-56  chrome: scheme loading remote content
    + MFSA 2006-55 Crashes with evidence of memory corruption (rv:1.8.0.5)
    + MFSA 2006-54 XSS with XPCNativeWrapper(window).Function(...)
    + MFSA 2006-53 UniversalBrowserRead privilege escalation
    + MFSA 2006-52 PAC privilege escalation using Function.prototype.call
    + MFSA 2006-51 Privilege escalation using named-functions and redefined "new Object()"
    + MFSA 2006-50 JavaScript engine vulnerabilities
    + MFSA 2006-48 JavaScript new Function race condition
    + MFSA 2006-47 Native DOM methods can be hijacked across domains
    + MFSA 2006-46 Memory corruption with simultaneous events
    + MFSA 2006-45 Javascript navigator Object Vulnerability
    + MFSA 2006-44 Code execution through deleted frame reference

* Thu Jun 08 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.4-alt1
- New version.
- Fixed:
    + MFSA 2006-43 Privilege escalation using addSelectionListener
    + MFSA 2006-42 Web site XSS using BOM on UTF-8 pages
    + MFSA 2006-41 File stealing by changing input type (variant)
    + MFSA 2006-39 "View Image" local resource linking (Windows)
    + MFSA 2006-38 Buffer overflow in crypto.signText()
    + MFSA 2006-37 Remote compromise via content-defined setter on object prototypes
    + MFSA 2006-36 PLUGINSPAGE privileged JavaScript execution 2
    + MFSA 2006-35 Privilege escalation through XUL persist
    + MFSA 2006-34 XSS viewing javascript: frames or images from context menu
    + MFSA 2006-33 HTTP response smuggling
    + MFSA 2006-32 Fixes for crashes with potential memory corruption
    + MFSA 2006-31 EvalInSandbox escape (Proxy Autoconfig, Greasemonkey)

* Fri May 12 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.3-alt1
- New version.
- Build libxul library.
- Fixed:
    + MFSA 2006-30 Deleted object reference when designMode="on".

* Wed Mar 15 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.1-alt2
- bugfix build.
- include fix
- plugins directory fix;

* Mon Feb 13 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.1-alt1
- New version 1.5.0.1
- Buildrequires updated for xorg-7.0 
- run-firefox script bugfix:
  * usage update
  * plugins search path (x86_64)
  * unparseable commands handling
- bugfix: #7334, #7682, #8757, #8784, #9017

* Sun Dec 04 2005 Alexey Gladkov <legion@altlinux.ru> 1.5-alt1
- New version 1.5 .
- Spec cleanup.
- Build with external rpm-build-firefox .
- Build with system NSS and NSPR.
- Unused libraries removed.
- Rpm mascros bugfix.
  * fix for new rpm.
  * change extension installation sheme (again).
- Default preference tunning.
- Startup script rewritten. Now it is single script.
  * command line shortcut added: altfaq:NUM .
- SVG support enabled.
- directory /usr/share/firefox-@version@/extensions was added to extensions search path .
  * this location is controled by the option extensions.dir.extensions .
- Bug: #7682, #7801, #7856, #7949 fixed.

* Tue Aug 16 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.6-alt4
- major bugfix.
- build with official branding.
- x86_64 compatibility addon (patch20, patch21).

* Sun Aug 07 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.6-alt3
- release version.
- firsttime script added.
- SVG support disabled.
- Patch #2 bugfix (bug: #7682)

* Sun Jul 24 2005 LAKostis <lakostis at altlinux.ru> 1.0.6-alt2.cvs
- fix -nox patch.
- add gssapi detection and build fixes from mhz@.

* Tue Jul 19 2005 LAKostis <lakostis at altlinux.ru> 1.0.6-alt1.cvs
- new version from aviary branch fixing various bugs:
  + MFSA2005-54
  + Restore API compatibility for extensions and web applications 
    that did not work in Firefox 1.0.5.
  
* Mon Jul 11 2005 LAKostis <lakostis at altlinux.ru> 1.0.5-alt2.cvs
- new version from aviary branch;

* Wed Jun 22 2005 LAKostis <lakostis at altlinux.ru> 1.0.5-alt1.cvs
- new version from aviary branch fixing various security bugs;
- fix: #4846, #5101, #7126 (legion).
- if_{with,without} debug - added (legion).
- keyword 'altbug:' added, patch2 updated (legion).
- postin/postun-scripts scripts bugfixes (legion).
- triggers added for trash cleanup (legion).

* Mon Jun 20 2005 LAKostis <lakostis at altlinux.ru> 1.0.5-alt0.cvs
- new version from aviary branch;
- fix #6595;
- add switches for svg/xprint easy builds.
- update alt-prefs-tuning.patch (disable annoying default browser dialog).

* Sun Jun 12 2005 LAKostis <lakostis at altlinux.ru> 1.0.4-alt1
- new version;
- SA15601 security fix;
- BuildRequires cleanup (remove xorg-x11-libs-static).

* Thu Apr 21 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.3-alt1
- new version;
- requires fix;

* Wed Apr 13 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.2-alt1
- new version;
- RPATH fix;
- NoX patch was rewritten;

* Sun Mar 06 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.1-alt2
- rpm macros was updated;

* Fri Feb 25 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.1-alt1
- new version;
- patch9 was added (mozilla Bug #123315);
- patch10, patch11 was added (#6151);

* Mon Feb 14 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt7
- plugins path bugfix;
- svg support added;
- x86_64 compatibility added (thx mouse@);

* Tue Feb 01 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt6
- update patch firefox-1.0-20050201-alt-nox.patch 
  * uninstall-global-theme command-line option was added;
  * update-register command-line option was added;
- firefox-1.0-alt-rpm-scripts.tar.bz2 bugfix;

* Thu Jan 27 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt5
- disable svg support becouse svg layout lead to segfault 
  when mozilla compile with gcc3.4 .
- search plugins was moved into the standalone rpm package.

* Wed Jan 19 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt4
- Rebuilt with libstdc++.so.6.

* Wed Jan 05 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt3
- new version;
- browser-plugins-npapi support added;
- new icons default icons(thx shrek@);
- option uninstall-global-extension was fixed;

* Wed Nov 03 2004 Alexey Gladkov <legion@altlinux.ru> 1.0-alt2.rc1
- extension sheme changes;
- postin/preun scripts chenges;

* Mon Oct 18 2004 Alexey Gladkov <legion@altlinux.ru> 1.0-alt2.PR
- new default extensions added;
- protocol 'mailto' external handler added; 
- firefox.macro changed;
- postun script changed;
- icons changed;

* Thu Sep 30 2004 Alexey Gladkov <legion@altlinux.ru> 1.0-alt1.PR
- New version 1.0PR;
- New extension scheme;
- Add:
    * New option 'run-without-x' added (mouse, legion);
    * SVG support added;
    * Certificate (ALT Linux CA Root) added;
    * ALT Linux BTS search plugin added;
    * RPATH added to all binary files;
- bug #4284 fixed;

* Fri May 28 2004 Alexey Gladkov <legion@altlinux.ru> 0.8-alt4
- Move back some changes at alt3 build.
- Bug #4157 fixed.

* Fri Apr 30 2004 Alexey Gladkov <legion@altlinux.ru> 0.8-alt3.1
- viewsource protocol was added.

* Thu Apr 29 2004 Alexey Gladkov <legion@altlinux.ru> 0.8-alt3
- Minimize buildin extensions;
- Disable debug output;
- Disable some options:
  + disable JavaScript debug library;
  + disable LDAP support;
  + disable logging facilities;
- Necko protocols cleanup;

* Tue Feb 24 2004 Alexey Gladkov <legion@altlinux.ru> 0.8-alt2
- Splash screen added (thx sadist@);
- Search plugins added;
- Remove devel package Conflicts;
- Change rebuild-database.sh script. Script must be run only as root;
- Change locale hack.

* Wed Feb 11 2004 Alexey Gladkov <legion@altlinux.ru> 0.8-alt1
- Mozilla Firebird becomes Mozilla Firefox. Mozilla's next 
  generation browser has changed names (again);
- New version;

* Sun Jan 11 2004 Alexey Gladkov <legion@altlinux.ru> 0.7-alt2
- Spec changes.
- run-mozilla.sh script patch.

* Tue Dec 30 2003 Alexey Gladkov <legion@altlinux.ru> 0.7-alt1
- first build for ALT Linux.
- rpm macro created.
- new scheme loading extensions added (thx force@)
