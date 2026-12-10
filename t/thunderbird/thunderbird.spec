%define _unpackaged_files_terminate_build 1

%def_without check

%ifarch %ix86
# This is necessary to avoid rustc-LLVM ERROR: out of memory.
%def_without debuginfo
%else
%def_with debuginfo
%endif

%define tbird_cid        \{3550f703-e582-4d05-9a08-453d09bdfdc6\}
%define tbird_prefix     %_libdir/thunderbird
%define tbird_datadir    %_datadir/thunderbird
%define tbird_idldir     %_datadir/idl/thunderbird
%define tbird_includedir %_includedir/thunderbird
%define tbird_develdir   %tbird_prefix-devel

Name: thunderbird
Version: 162.0
Release: alt1

Summary: Thunderbird is Mozilla's e-mail client
License: MPL-2.0
Group: Networking/Mail
URL: https://www.thunderbird.net
VCS: https://github.com/thunderbird/thunderbird-desktop.git
ExclusiveArch: %thunderbird_arches

Source0: %name-%version.tar.zst
Source1: thunderbird.cpp
Source3: thunderbird.desktop
Source4: thunderbird-mozconfig
Source5: thunderbird-default-prefs.js
Source6: l10n.tar
Source7: comm.tar.zst
Source8: list
Patch0: %name-%version-alt.patch
Patch1: gecko-%version-alt.patch

Provides: mailclient
Requires: hunspell-en
# ALT #40907
Requires: libotr5

BuildRequires(pre): rpm-macros-thunderbird
BuildRequires(pre): mozilla-common-devel
BuildRequires(pre): browser-plugins-npapi-devel
# Python requires
BuildRequires: /dev/shm
# Rust requires
BuildRequires: /proc
BuildRequires: clang
BuildRequires: clang-devel
BuildRequires: llvm-devel
%ifarch loongarch64
BuildRequires: binutils
%else
BuildRequires: lld-devel
%endif
%ifarch armh %{ix86}
%filter_from_requires /libc.so.6(GLIBC_PRIVATE)/d
BuildRequires: gcc
BuildRequires: gcc-c++
%endif
BuildRequires: libstdc++-devel
BuildRequires: rust-cargo
BuildRequires: cbindgen
BuildRequires: libXt-devel libX11-devel libXext-devel libXft-devel libXScrnSaver-devel
BuildRequires: libXcursor-devel
BuildRequires: libXi-devel
BuildRequires: libXcomposite-devel
BuildRequires: libXdamage-devel
BuildRequires: libcurl-devel libgtk+2-devel libgtk+3-devel libhunspell-devel libjpeg-devel
BuildRequires: xorg-cf-files chrpath alternatives yasm
BuildRequires: zip unzip
BuildRequires: bzlib-devel zlib-devel
BuildRequires: libcairo-devel libpixman-devel
BuildRequires: libGL-devel
BuildRequires: libwireless-devel
BuildRequires: libalsa-devel
BuildRequires: libnotify-devel
BuildRequires: libevent-devel
BuildRequires: libproxy-devel
BuildRequires: libshell
BuildRequires: libvpx-devel
BuildRequires: libgio-devel
BuildRequires: libfreetype-devel fontconfig-devel
BuildRequires: libstartup-notification-devel
BuildRequires: libffi-devel
BuildRequires: gstreamer-devel gst-plugins-devel
BuildRequires: libopus-devel
BuildRequires: libpulseaudio-devel
BuildRequires: libdbus-devel libdbus-glib-devel
BuildRequires: node
BuildRequires: nasm
BuildRequires: libxkbcommon-devel
BuildRequires: libdrm-devel
BuildRequires: libaom-devel
BuildRequires: libdav1d-devel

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
BuildRequires: pkgconfig(gtk+-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(harfbuzz)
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
BuildRequires: python3-base
BuildRequires: python3(click)
BuildRequires: python3(curses)
BuildRequires: python3(hamcrest)
BuildRequires: python3(pip)
BuildRequires: python3(setuptools)
BuildRequires: python3(sqlite3)
BuildRequires: python3(typing_extensions)
# A copy of the imp module that was removed in python3.12
# It shouldn't be used, should use `importlib.metadata` instead
BuildRequires: python3(imp)
BuildRequires: libnspr-devel
BuildRequires: libnss-devel
%if_with check
# certutil and pk12util, which the mochitest harness builds its profile with
BuildRequires: nss-utils
# upstream runs the browser-chrome tests under Xvfb, and some of them fail
# headless, where focus and screen size do not behave
BuildRequires: xvfb-run xorg-xvfb
%endif
BuildRequires: autoconf_2.13
%set_autoconf_version 2.13

%description
Thunderbird is Mozilla's next generation e-mail client. Thunderbird makes
emailing safer, faster and easier than ever before and can also scale to meet
the most sophisticated organizational needs.

The package contains Lightning - an integrated calendar for Thunderbird.

%prep
%setup -a6 -a7
awk '$2 == "gecko-%version" { found=1 } END { exit !found }' %SOURCE8
pushd comm
%patch0 -p1
popd
%patch1 -p1

# Git archives lack the sourcestamp.txt generated for release tarballs.
comm_rev=$(awk '$2 == "%version" {print $1}' %SOURCE8)
test -n "$comm_rev"
cp -fv %SOURCE4 .mozconfig
cat >> .mozconfig <<EOF
export COMM_HEAD_REPOSITORY=https://github.com/thunderbird/thunderbird-desktop
export COMM_HEAD_REV=$comm_rev
EOF
cat >> .mozconfig <<'EOF'
ac_add_options --prefix="%_prefix"
ac_add_options --libdir="%_libdir"
%if_without check
ac_add_options --disable-tests
%endif
%ifnarch armh %{ix86} ppc64le loongarch64
ac_add_options --enable-linker=lld
%endif
%ifarch %{arm} %{ix86}
# See linker flags in the build section.
ac_add_options --enable-linker=bfd
%endif
%ifnarch x86_64
ac_add_options --disable-webrtc
%endif
%ifarch armh %{ix86} x86_64
ac_add_options --disable-elf-hack
%endif
%ifarch armh
ac_add_options --disable-av1
ac_add_options --disable-rust-simd
%endif
EOF

cat >> .mozconfig <<EOF
ac_add_options --disable-crashreporter
%if_with debuginfo
ac_add_options --disable-strip
ac_add_options --disable-install-strip
ac_add_options --enable-debug-symbols
%else
ac_add_options --enable-strip
ac_add_options --enable-install-strip
ac_add_options --disable-debug-symbols
%endif
EOF

# Non blocking stdout for NodeJS
cat > "/tmp/node-stdout-nonblocking-wrapper" << ENDL.
#!/bin/sh
exec /usr/bin/node "\$@" 2>&1 | cat -
ENDL.
chmod +x /tmp/node-stdout-nonblocking-wrapper
echo 'export NODEJS="/tmp/node-stdout-nonblocking-wrapper"' >> .mozconfig

rm -rf -- third_party/python/setuptools/setuptools*
rm -rf -- third_party/python/setuptools/pkg_resources
rm -rf -- third_party/python/click/click*
rm -rf -- third_party/python/pip/pip*

%build
%add_optflags %optflags_shared
%add_findprov_lib_path %tbird_prefix

# Add fake RPATH
rpath="/$(printf %%s '%tbird_prefix' |tr '[:print:]' '_')"
export LDFLAGS="$LDFLAGS -Wl,-rpath,$rpath"

export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=system
export MOZ_APP_REMOTINGNAME="thunderbird"

./mach configure
./mach build

MOZ_LANGPACK_ID="$(grep MOZ_LANGPACK_EID comm/mail/locales/Makefile.in | cut -f2 -d @)"
pushd l10n
for LANG in *; do
	USED_LANGPACK_ID=$(grep langpack- ${LANG}/manifest.json | tr '"' ' ' | awk '{print $3}' | cut -f2-3 -d @)
	if [ "${USED_LANGPACK_ID}" != "${MOZ_LANGPACK_ID}" ]; then
		echo "MOZ_LANGPACK_ID mismatch! '${USED_LANGPACK_ID}' != '${MOZ_LANGPACK_ID}'" ;
		echo "thunderbird-l10n l10n source '${LANG}' uses a different MOZ_LANGPACK_ID than defined in comm/mail/locales/Makefile.in!";
		exit 1 ;
	fi
done
popd

# This is necessary to configure the environment variables.
# It is written in C so that the process in the ps has the right name.
clang++ \
	-Wall -Wextra \
	-DMOZ_PLUGIN_PATH=\"%browser_plugins_path\" \
	-DMOZ_PROGRAM=\"%tbird_prefix/thunderbird-bin\" \
	-DMOZ_DIST_BIN=\"%tbird_prefix\"\
	%SOURCE1 -o thunderbird

%install
export SHELL=/bin/sh
export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=system
mkdir -p \
	%buildroot/%_bindir \
	%buildroot/%mozilla_arch_extdir/%tbird_cid \
	%buildroot/%mozilla_noarch_extdir/%tbird_cid \
	%buildroot/%_datadir/applications \
	#

DESTDIR=%buildroot ./mach install

MOZ_LANGPACK_ID="$(grep MOZ_LANGPACK_EID comm/mail/locales/Makefile.in | cut -f2 -d @)"
pushd l10n
for LANG in * ; do
	locale=$(basename ${LANG})
	lowercase_locale=$(echo ${locale} | tr 'A-Z' 'a-z')
	echo "preparing and working on 'thunderbird-l10n-${lowercase_locale}  (langpack-${locale}@${MOZ_LANGPACK_ID}.xpi)"
	mkdir -p %buildroot/%mozilla_noarch_extdir/%tbird_cid/langpack-${locale}@${MOZ_LANGPACK_ID}
	cp -rf $LANG/* %buildroot/%mozilla_noarch_extdir/%tbird_cid/langpack-${locale}@${MOZ_LANGPACK_ID}/
done
popd

(set +x
	for f in %buildroot/%tbird_develdir/*; do
		[ -L "$f" ] || continue

		t="$(readlink "$f")"
		r="$(relative "${t#%buildroot}" "${f#%buildroot}")"

		ln -vnsf -- "$r" "$f"
	done
)

(set +x
	mkdir -pv %buildroot/%tbird_prefix/dictionaries
	rm -vrf -- %buildroot/%tbird_prefix/dictionaries/*
	for suf in aff dic; do
		t="$(relative %_datadir/myspell/en_US.$suf %tbird_prefix/dictionaries/)"
		ln -vs "$t" %buildroot/%tbird_prefix/dictionaries/en-US.$suf
	done
)

rm -rf -- \
	%buildroot/%_bindir/thunderbird \
	%buildroot/%tbird_prefix/js \
	%buildroot/%tbird_prefix/regxpcom \
	%buildroot/%tbird_prefix/xpcshell \
	%buildroot/%tbird_prefix/xpidl \
	%buildroot/%tbird_prefix/xpt_dump \
	%buildroot/%tbird_prefix/xpt_link \
	%buildroot/%tbird_prefix/nsinstall \
	%buildroot/%tbird_prefix/removed-files \
	%buildroot/%tbird_prefix/thunderbird \
	%buildroot/%tbird_prefix/run-mozilla.sh \
	%buildroot/%tbird_prefix/README.txt \
	#

install -m755 thunderbird %buildroot/%_bindir/thunderbird
install -Dpm644 %SOURCE3 %buildroot/%_desktopdir/thunderbird.desktop
# install altlinux-specific configuration
install -Dpm644 %SOURCE5 %buildroot/%tbird_prefix/defaults/pref/all-altlinux.js

# icons
for s in 16 22 24 32 48 64 128 256; do
	install -Dpm644 \
		comm/mail/branding/thunderbird/default$s.png \
		%buildroot/%_iconsdir/hicolor/${s}x${s}/apps/thunderbird.png
done
install -Dm644 comm/mail/branding/thunderbird/TB-symbolic.svg \
        %buildroot%_iconsdir/hicolor/symbolic/apps/thunderbird-symbolic.svg

# Add real RPATH
(set +x
	rpath="/$(printf %%s '%tbird_prefix' |tr '[:print:]' '_')"

	find \
		%buildroot%tbird_prefix \
		%buildroot%mozilla_arch_extdir/%tbird_cid \
	-type f |
	while read f; do
		t="$(readlink -ev "$f")"

		file "$t" | fgrep -qs ELF || continue

		if chrpath -l "$t" | egrep -qs "R(UN)?PATH=$rpath"; then
			chrpath -r "%tbird_prefix" "$t"
		fi
	done
)

%check
export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=system

# We build against the system NSS, so its tools are not where the harness
# looks for them, next to the binaries it is about to run.
ln -sfv %_bindir/certutil %_bindir/pk12util objdir/dist/bin/

mkdir -p /tmp/.X11-unix
xvfb-run -a -s '-screen 0 1920x1080x24' ./mach mochitest comm/
./mach xpcshell-test comm/

%files
%doc AUTHORS
%_bindir/*
%tbird_prefix
%mozilla_arch_extdir/%tbird_cid
%mozilla_noarch_extdir/%tbird_cid
%defattr(0644,root,root,0755)
%_datadir/applications/thunderbird.desktop
%_iconsdir/hicolor/*/apps/thunderbird.png
%_iconsdir/hicolor/symbolic/apps/thunderbird-symbolic.svg

%changelog
* Wed Dec 09 2026 Ajrat Makhmutov <rauty@altlinux.org> 162.0-alt1
- New version.
- Attach files pasted from the clipboard (Mozilla bug 480736).
- Suppress empty or stale Today Pane tooltips (Closes: 61745).
- Compact the account removal result dialog (Closes: 61763).
- Disable automatic donation appeals by default (antohami@).
- Fixes:
  + CVE-2026-147702: Crash when classifying a crafted email with the junk mail filter
  + CVE-2026-147703: Sender spoofing through a bare carriage return in message headers
  + CVE-2026-147704: S/MIME certificate e-mail addresses not covered by name constraints
  + CVE-2026-147717: Denial-of-service via malformed S/MIME message
  + CVE-2026-147705: Incorrect "From " escaping when writing messages to local mbox folders
  + CVE-2026-147706: Responses to encrypted calendar invitations were sent unencrypted
  + CVE-2026-147707: Content injection through a quoted VALUE parameter in calendar invitations
  + CVE-2026-147141: Information disclosure in the Toolkit component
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

* Sat Nov 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 161.0-alt1
- New version.
- Show attachment icons for unopened EWS messages (Mozilla Bug 2060849).
- Fixes:
  + CVE-2026-136226: Sender address spoofing in OpenPGP signed messages
  + CVE-2026-136227: IMAP command injection and JavaScript execution when opening a crafted email
  + CVE-2026-136228: Signature date check not applied to encrypted OpenPGP messages
  + CVE-2026-136229: Signature date check bypassed with a missing, invalid or repeated Date header
  + CVE-2026-136230: CardDAV server credentials could be sent to an HTTP proxy
  + CVE-2026-136231: Local file disclosure through dragged external attachments
  + CVE-2026-130020: Privilege escalation due to incorrect boundary conditions in the Graphics: CanvasWebGL component on Android
  + CVE-2026-130021: Use-after-free in the Audio/Video: Playback component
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
  + CVE-2026-135590: Use-after-free in the Storage: Cache API component
  + CVE-2026-135591: Incorrect boundary conditions in the Widget: Gtk component
  + CVE-2026-135592: Spoofing issue in the Site Permissions component
  + CVE-2026-135593: Incorrect boundary conditions in the Widget component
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

* Thu Nov 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0-alt4
- Declare system typing_extensions as a build dependency for mach.

* Thu Nov 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0-alt3
- Restore drag-and-drop of EWS attachments to Dolphin (Mozilla Bug 2095181).

* Fri Nov 13 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0-alt2
- Fix FTBFS with system Pydantic by using system typing_extensions.

* Wed Nov 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 160.0-alt1
- New version.
- Fixes:
  + CVE-2026-126132: Attachments could be replaced with local file content when forwarding
  + CVE-2026-126133: Calendar server credentials could be sent to an HTTP proxy
  + CVE-2026-126134: Feed subscriptions could leak NTLM credentials on Windows
  + CVE-2026-126135: SMTP and POP3 response injection when using STARTTLS
  + CVE-2026-126136: OAuth2 access token could be sent over an unencrypted connection with Exchange accounts
  + CVE-2026-120572: Incorrect boundary conditions in the Layout: Block and Inline component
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

* Wed Oct 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 159.0-alt1
- New version (Closes: 61234).
- Fixes:
  + CVE-2026-118174: Displaying a message could load an attacker-chosen URL through an OpenPGP key attachment
  + CVE-2026-118175: Content of other messages could be included when replying to a crafted message
  + CVE-2026-118176: Bypass of remote UNC path restriction in mailbox: URLs
  + CVE-2026-118177: Calendar discovery accepted local file and remote network share locations
  + CVE-2026-118178: RSS feed could redirect its subscription to a local file or network share
  + CVE-2026-118179: Request forgery via news: links
  + CVE-2026-118180: Matrix homeserver could redirect the chat session to a local file or network share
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

* Thu Oct 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 158.0.1-alt1
- New version.
- Fix the selected calendar name turning invisible while
  the calendar deletion prompt is open (Closes: 57477).
- Fix Add Address Book reopening the account setup on
  the first run without accounts (Closes: 61039).
- Default the spellchecker dictionary to the interface
  language instead of English (Closes: 40015).
- Fix black event and task description text in the dark theme (Closes: 61166).
- Fixes:
  + CVE-2026-113866: Account password sent unencrypted during Exchange account setup
  + CVE-2026-113867: Stanza injection in XMPP chat
  + CVE-2026-113868: Uninitialized memory disclosure and out-of-bounds read in POP3 and SMTP NTLM authentication
  + CVE-2026-113869: Use-after-free in S/MIME decryption during a security device password prompt
  + CVE-2026-113399: Incorrect boundary conditions in the SVG component
  + CVE-2026-113470: Cryptographic issue in the Security Block-lists, Allow-lists, and other State component
  + CVE-2026-113400: Uninitialized memory in the Audio/Video: cubeb component
  + CVE-2026-113401: Denial-of-service in the PDF Viewer component

* Wed Oct 14 2026 Ajrat Makhmutov <rauty@altlinux.org> 158.0-alt1
- New version.
- Fix emoji drawn in black and white when the system font
  is a fontconfig generic alias like Sans Serif (Closes: 60882).
- Fixes:
  + CVE-2026-110247: Integer overflow in libmime buffer growth could lead to heap corruption
  + CVE-2026-110249: Denial-of-service in the Exchange email component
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
  + CVE-2026-106016: Mitigation bypass in the File Handling component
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

* Fri Oct 02 2026 Ajrat Makhmutov <rauty@altlinux.org> 157.0.1-alt1
- New version.

* Thu Oct 01 2026 Ajrat Makhmutov <rauty@altlinux.org> 157.0-alt1
- New version.
- Fix an EWS account showing no folders when the server rejects
  one of the requested well-known folder IDs (Closes: 60098).
- Fixes:
  + CVE-2026-103500: Heap buffer overflow opening large email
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
  + CVE-2026-100824: Privilege escalation in the Places component
  + CVE-2026-100825: Use-after-free in the JavaScript Engine: JIT component
  + CVE-2026-100826: Denial-of-service in the Storage: StorageManager component
  + CVE-2026-100828: Mitigation bypass in the Bookmarks & History component
  + CVE-2026-100829: Mitigation bypass in the DOM: Security component
  + CVE-2026-100830: Mitigation bypass in the DOM: Navigation component
  + CVE-2026-100831: Use-after-free in the DOM: UI Events & Focus Handling component

* Wed Sep 23 2026 Ajrat Makhmutov <rauty@altlinux.org> 156.0.1-alt1
- New version.
- Drop the new-mail sound patch rejected upstream: the Xfce
  event-sounds default is not a Thunderbird bug.
- Rework the chat message style patch after upstream review.

* Thu Sep 17 2026 Ajrat Makhmutov <rauty@altlinux.org> 156.0-alt1
- New version.
- Fix cut and copy in the calendar view context menu (Closes: 58706).
- Restore the task tree observers when its frame is rebuilt (Closes: 48425).
- Fixes:
  + CVE-2026-92238: Ambiguous parsing of mail headers
  + CVE-2026-92239: Buffer overrun in IMAP
  + CVE-2026-92240: Out-of-bounds read in IMAP response parser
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

* Thu Sep 10 2026 Ajrat Makhmutov <rauty@altlinux.org> 155.0.1-alt1
- New version.

* Wed Sep 02 2026 Ajrat Makhmutov <rauty@altlinux.org> 155.0-alt1
- New version.
- Fixes:
  + CVE-2026-84639: Uninitialized memory in MIME parsing
  + CVE-2026-84640: One byte overflow read in mail parser
  + CVE-2026-84641: Information disclosure due to malicious IMAP server response
  + CVE-2026-84642: Allowed UNC hostnames for attachments interpreted as a regular expression
  + CVE-2026-84118: Use-after-free in the JavaScript: GC component
  + CVE-2026-84119: Sandbox escape due to use-after-free in the DOM: Navigation component
  + CVE-2026-84120: Use-after-free in the Audio/Video component
  + CVE-2026-84121: Sandbox escape due to use-after-free in the DOM: Security component
  + CVE-2026-84122: Use-after-free in the Audio/Video component
  + CVE-2026-84123: Privilege escalation due to use-after-free in the Graphics: WebGPU component
  + CVE-2026-84124: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-84125: Use-after-free in the DOM: Core & HTML component
  + CVE-2026-84126: Incorrect boundary conditions in the Layout: Grid component
  + CVE-2026-84128: Privilege escalation in the WebDriver BiDi component
  + CVE-2026-84129: Site isolation issue in the DOM: Navigation component
  + CVE-2026-84130: Information disclosure in the Graphics: WebGPU component
  + CVE-2026-84131: Privilege escalation due to invalid pointer in the Graphics component
  + CVE-2026-84132: Information disclosure in the Networking: HTTP component
  + CVE-2026-84133: Site isolation issue in the DOM: Push Subscriptions component
  + CVE-2026-84134: Other issue in the Profile Backup component
  + CVE-2026-84136: Other issue in the DOM: Navigation component
  + CVE-2026-84137: Spoofing issue in the DOM: Core & HTML component
  + CVE-2026-84138: Denial-of-service in the PDF Viewer component
  + CVE-2026-84139: Clickjacking issue in the DOM: Events component
  + CVE-2026-84140: Site isolation issue in the DOM: Navigation component
  + CVE-2026-84141: Integer overflow in the Graphics: ImageLib component
  + CVE-2026-84142: Internally found bugs fixed in Thunderbird 155
  + CVE-2026-84143: Internally found bugs fixed in Thunderbird 155, Thunderbird ESR 153.2 and Thunderbird ESR 140.15
  + CVE-2026-84144: Internally found bugs fixed in Thunderbird 155 and Thunderbird ESR 153.2
  + CVE-2026-84145: Internally found bugs fixed in Thunderbird 155, Thunderbird ESR 153.2 and Thunderbird ESR 140.15

* Thu Aug 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 154.0-alt1
- New version.
- Fix FTBFS:
  + Add patch fixing the X11 Success macro clash with mozpkix;
  + Add patch fixing rust target detection with rustc 1.98.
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
  + CVE-2026-74976: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-74977: Integer overflow in the Graphics component
  + CVE-2026-74978: Clickjacking issue in the Widget component
  + CVE-2026-74979: Mitigation bypass in the Add-ons Manager component
  + CVE-2026-74981: Site isolation issue in the Audio/Video: Web Codecs component
  + CVE-2026-74982: Denial-of-service in the Widget component
  + CVE-2026-74983: Mitigation bypass in the Data Loss Prevention component
  + CVE-2026-74984: Race condition in the JavaScript Engine component
  + CVE-2026-74985: Privilege escalation in the Enterprise Policies component
  + CVE-2026-74986: Site isolation issue in the CSS Parsing and Computation component
  + CVE-2026-74987: Internally found bugs fixed in Thunderbird ESR 140.14, Thunderbird ESR 153.1 and Thunderbird 154
  + CVE-2026-74988: Internally found bugs fixed in Thunderbird ESR 153.1 and Thunderbird 154
  + CVE-2026-74989: Internally found bugs fixed in Thunderbird 154
  + CVE-2026-74990: Internally found bugs fixed in Thunderbird ESR 140.14, Thunderbird ESR 153.1 and Thunderbird 154

* Wed Aug 12 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0.3-alt1
- New version.

* Tue Aug 04 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0.2-alt1
- New version.

* Fri Jul 24 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0.1-alt1
- New version.

* Wed Jul 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 153.0-alt1
- New version.
- Fixes:
  + CVE-2026-14899: Off-by-one out of bounds read in MIME header parser for forwarding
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
  + CVE-2026-16374: Information disclosure in the Framework component in DevTools
  + CVE-2026-16375: Site isolation issue in the Networking: HTTP component
  + CVE-2026-16376: Denial-of-service in the Graphics: WebGPU component
  + CVE-2026-16377: Mitigation bypass in the PDF Viewer component
  + CVE-2026-16378: Other issue in the DOM: Copy & Paste and Drag & Drop component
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
  + CVE-2026-16398: Site isolation issue in the Graphics component
  + CVE-2026-16399: Site isolation issue in the DOM: Navigation component
  + CVE-2026-16400: Information disclosure in the DOM: Security component
  + CVE-2026-16401: Privilege escalation in the Data Loss Prevention component
  + CVE-2026-16402: Integer overflow in the Graphics: ImageLib component
  + CVE-2026-16403: Spoofing issue in the Address Bar component
  + CVE-2026-16405: Information disclosure in the Networking: WebSockets component
  + CVE-2026-16406: Mitigation bypass in the Networking component
  + CVE-2026-16407: Mitigation bypass in the DOM: Service Workers component
  + CVE-2026-16408: Integer overflow in the Audio/Video: Playback component
  + CVE-2026-16409: Invalid pointer in the Security: PSM component
  + CVE-2026-16410: JIT miscompilation in the JavaScript Engine: JIT component
  + CVE-2026-16411: Memory safety bugs fixed in Thunderbird 153
  + CVE-2026-16412: Memory safety bugs fixed in Thunderbird ESR 140.13 and Thunderbird 153
  + CVE-2026-16360: Memory safety bugs fixed in Thunderbird ESR 140.13 and Thunderbird 153

* Wed Jul 01 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-57962: Denial-of-service via malicious LDAP address-book server
  + CVE-2026-57963: Chat UI manipulation by injection
- Disable the chat/instant-messaging feature by default via
  mail.chat.enabled (Closes: 44712, 52473, 56109, 57572).

* Wed Jun 17 2026 Ajrat Makhmutov <rauty@altlinux.org> 152.0-alt1
- New version.
- Fixes:
  + CVE-2026-12289: Privilege escalation in the Graphics: WebRender component
  + CVE-2026-12290: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12291: Use-after-free in the Networking: HTTP component
  + CVE-2026-12292: Incorrect boundary conditions in the Web Audio component
  + CVE-2026-12293: Use-after-free in the Graphics: WebGPU component
  + CVE-2026-12294: Sandbox escape in the DOM: Workers component
  + CVE-2026-12295: Sandbox escape in the DOM: Navigation component
  + CVE-2026-12296: Sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-12297: Sandbox escape due to incorrect boundary conditions in the Networking component
  + CVE-2026-12298: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12299: JIT miscompilation in the DOM: Core & HTML component
  + CVE-2026-12300: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12301: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12302: Mitigation bypass in the DOM: Security component
  + CVE-2026-12303: Information disclosure due to incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-12304: Same-origin policy bypass in the Networking: Cookies component
  + CVE-2026-12305: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12306: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12307: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12308: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12309: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12310: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12311: Information disclosure, sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-12312: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12313: Information disclosure, sandbox escape in the Security: Process Sandboxing component
  + CVE-2026-12314: Memory safety bug fixed in Thunderbird 152
  + CVE-2026-12315: Mitigation bypass in the DOM: Security component
  + CVE-2026-12316: Mitigation bypass in the DOM: Security component
  + CVE-2026-12317: Memory safety bug fixed in Thunderbird 152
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

* Wed May 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0.1-alt1
- New version.
- Disable the native textarea resize
  handle on the chat input (Closes: 56736).
- Fix default size and layout of the
  chat Accounts window (Closes: 57571).
- Fix Matrix chat infinite SSO browser reopen loop when the
  "Save Token" account option is disabled.

* Sat May 23 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0-alt4
- Stop the chat tooltip from resizing after it is shown when
  buddy info arrives asynchronously (Closes: 45202).
- Play the new-mail sound even when the desktop has event sounds
  disabled (Closes: 39260).
- Apply message-style changes to already-open chat conversations
  without restart (Closes: 56121).

* Fri May 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0-alt3
- Fix OpenPGP account settings buttons being
  clipped when the pane is narrow (Closes: 59272).
- Add the Yandex search engine to the
  bundled search configuration (Closes: 49609).

* Thu May 21 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0-alt2
- Fix OpenPGP key wizard buttons being clipped off the window on
  GNOME/Wayland when creating a new key pair (Closes: 59271).

* Wed May 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 151.0-alt1
- New version.
- Fixes:
  + CVE-2026-8946: Incorrect boundary conditions in the Audio/Video: Web Codecs component
  + CVE-2026-8947: Use-after-free in the DOM: Bindings (WebIDL) component
  + CVE-2026-8948: Same-origin policy bypass in the DOM: Networking component
  + CVE-2026-8949: Integer overflow in the Widget: Win32 component
  + CVE-2026-8950: Same-origin policy bypass in the Networking: HTTP component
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
  + CVE-2026-8973: Memory safety bugs fixed in Thunderbird 151
  + CVE-2026-8974: Memory safety bugs fixed in Thunderbird 140.11 and Thunderbird 151
  + CVE-2026-8975: Memory safety bugs fixed in Thunderbird 140.11 and Thunderbird 151

* Mon May 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0.2-alt1
- New version.
- Fixes:
  + CVE-2026-8090: Use-after-free in the DOM: Networking component
  + CVE-2026-8092: Memory safety bugs fixed in Thunderbird ESR 140.10.2 and Thunderbird 150.0.2
  + CVE-2026-8093: Memory safety bugs fixed in Thunderbird 150.0.2

* Sat May 09 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0.1-alt2
- Gate the encoding_rs core::simd::Select import on Rust >= 1.95 so the
  FTBFS workaround keeps the package buildable with Rust 1.94 toolchains.

* Fri May 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 150.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-7320: Information disclosure due to incorrect boundary conditions in the Audio/Video component
  + CVE-2026-7322: Memory safety bugs fixed in Thunderbird ESR 140.10.1 and Thunderbird 150.0.1
  + CVE-2026-7323: Memory safety bugs fixed in Thunderbird ESR 140.10.1 and Thunderbird 150.0.1
  + CVE-2026-7324: Memory safety bugs fixed in Thunderbird 150.0.1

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

* Mon Apr 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 149.0.2-alt2
- Apply upstream fix for broken disabled state
  of tasks context menu (Closes: 58704).

* Sat Apr 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 149.0.2-alt1
- New version.
- Fix OTR query message split on newline (Closes: 40934).
- Fixes:
  + CVE-2026-5732: Incorrect boundary conditions, integer overflow in the Graphics: Text component
  + CVE-2026-5733: Incorrect boundary conditions in the Graphics: WebGPU component
  + CVE-2026-5731: Memory safety bugs fixed in Firefox ESR 115.34.1, Firefox ESR 140.9.1, Thunderbird ESR 140.9.1, Firefox 149.0.2 and Thunderbird 149.0.2
  + CVE-2026-5734: Memory safety bugs fixed in Firefox ESR 140.9.1, Thunderbird ESR 140.9.1, Firefox 149.0.2 and Thunderbird 149.0.2
  + CVE-2026-5735: Memory safety bugs fixed in Firefox 149.0.2 and Thunderbird 149.0.2

* Fri Apr 03 2026 Ajrat Makhmutov <rauty@altlinux.org> 149.0.1-alt1
- New version.

* Thu Mar 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 149.0-alt1
- New version.
- Fixes:
  + CVE-2026-3889: Spoofing issue in Thunderbird
  + CVE-2026-4371: Out of bounds read in IMAP parsing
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

* Sun Mar 15 2026 Ajrat Makhmutov <rauty@altlinux.org> 148.0.1-alt1
- New version.

* Sat Feb 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 148.0-alt2
- Update l10n for the 148.

* Wed Feb 25 2026 Ajrat Makhmutov <rauty@altlinux.org> 148.0-alt1
- New version.
- Fixes:
  + CVE-2026-2757: Incorrect boundary conditions in the WebRTC: Audio/Video component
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

* Fri Feb 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0.2-alt1
- New version.
- Fixes:
  + CVE-2026-2447: Heap buffer overflow in libvpx

* Thu Feb 12 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0.1-alt1
- New version.
- Fixes:
  + CVE-2026-0818: CSS-based exfiltration of the content from partially encrypted emails when allowing remote content

* Thu Jan 15 2026 Ajrat Makhmutov <rauty@altlinux.org> 147.0-alt1
- New version.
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
- New version.

* Thu Dec 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 146.0-alt1
- New version.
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

* Mon Nov 17 2025 Ajrat Makhmutov <rauty@altlinux.org> 145.0-alt1
- New version.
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
  + CVE-2025-13015: Spoofing issue in Thunderbird
  + CVE-2025-13027: Memory safety bugs fixed in Firefox 145 and Thunderbird 145

* Fri Oct 17 2025 Ajrat Makhmutov <rauty@altlinux.org> 144.0.1-alt1
- New version.
- Fix the new_argv to match the standard argv format in the wrapper.

* Wed Oct 15 2025 Ajrat Makhmutov <rauty@altlinux.org> 144.0-alt1
- New version.
- Fixes:
  + CVE-2025-11708: Use-after-free in MediaTrackGraphImpl::GetInstance()
  + CVE-2025-11709: Out of bounds read/write in a privileged process triggered by WebGL textures
  + CVE-2025-11710: Cross-process information leaked due to malicious IPC messages
  + CVE-2025-11711: Some non-writable Object properties could be modified
  + CVE-2025-11716: Sandboxed iframes allowed links to open in external apps (Android only)
  + CVE-2025-11712: An OBJECT tag type attribute overrode browser behavior on web resources without a content-type
  + CVE-2025-11713: Potential user-assisted code execution in "Copy as cURL" command
  + CVE-2025-11719: Use-after-free caused by the native messaging web extension API on Windows
  + CVE-2025-11714: Memory safety bugs fixed in Firefox ESR 115.29, Firefox ESR 140.4, Thunderbird ESR 140.4, Firefox 144 and Thunderbird 144
  + CVE-2025-11715: Memory safety bugs fixed in Firefox ESR 140.4, Thunderbird ESR 140.4, Firefox 144 and Thunderbird 144
  + CVE-2025-11721: Memory safety bug fixed in Firefox 144 and Thunderbird 144

* Sun Oct 12 2025 Ajrat Makhmutov <rauty@altlinux.org> 143.0.1-alt1
- New version.

* Wed Sep 17 2025 Ajrat Makhmutov <rauty@altlinux.org> 143.0-alt1
- New version.
- Fixes:
  + CVE-2025-10527: Sandbox escape due to use-after-free in the Graphics: Canvas2D component
  + CVE-2025-10528: Sandbox escape due to undefined behavior, invalid pointer in the Graphics: Canvas2D component
  + CVE-2025-10529: Same-origin policy bypass in the Layout component
  + CVE-2025-10530: Spoofing issue in the WebAuthn component in Firefox for Android
  + CVE-2025-10531: Mitigation bypass in the Web Compatibility: Tooling component
  + CVE-2025-10532: Incorrect boundary conditions in the JavaScript: GC component
  + CVE-2025-10533: Integer overflow in the SVG component
  + CVE-2025-10534: Spoofing issue in the Site Permissions component
  + CVE-2025-10536: Information disclosure in the Networking: Cache component
  + CVE-2025-10537: Memory safety bugs fixed in Firefox ESR 140.3, Thunderbird ESR 140.3, Firefox 143 and Thunderbird 143

* Wed Aug 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 142.0-alt1
- New version.
- Fixes:
  + CVE-2025-9179: Sandbox escape due to invalid pointer in the Audio/Video: GMP component
  + CVE-2025-9180: Same-origin policy bypass in the Graphics: Canvas2D component
  + CVE-2025-9181: Uninitialized memory in the JavaScript Engine component
  + CVE-2025-9182: Denial-of-service due to out-of-memory in the Graphics: WebRender component
  + CVE-2025-9187: Memory safety bugs fixed in Firefox 142 and Thunderbird 142
  + CVE-2025-9184: Memory safety bugs fixed in Firefox ESR 140.2, Thunderbird ESR 140.2, Firefox 142 and Thunderbird 142
  + CVE-2025-9185: Memory safety bugs fixed in Firefox ESR 115.27, Firefox ESR 128.14, Thunderbird ESR 128.14, Firefox ESR 140.2, Thunderbird ESR 140.2, Firefox 142 and Thunderbird 142

* Tue Jul 29 2025 Ajrat Makhmutov <rauty@altlinux.org> 141.0-alt1
- New version.
- Fixes:
  + CVE-2025-8027: JavaScript engine only wrote partial return value to stack
  + CVE-2025-8028: Large branch table could lead to truncated instruction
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

* Thu Jul 10 2025 Ajrat Makhmutov <rauty@altlinux.org> 140.0.1-alt1
- New version.

* Mon Jul 07 2025 Ivan A. Melnikov <iv@altlinux.org> 140.0-alt2
- NMU: Disable crashreporter on loongarch64 and riscv64
  as it does not support these architectures yet (fixes FTBFS)

* Sat Jul 05 2025 Ajrat Makhmutov <rauty@altlinux.org> 140.0-alt1
- New version.
- Security fixes:
  + CVE-2025-6424: Use-after-free in FontFaceSet
  + CVE-2025-6425: The WebCompat WebExtension shipped exposed a persistent UUID
  + CVE-2025-6426: No warning when opening executable terminal files on macOS
  + CVE-2025-6427: connect-src Content Security Policy restriction could be bypassed
  + CVE-2025-6429: Incorrect parsing of URLs could have allowed embedding of youtube.com
  + CVE-2025-6430: Content-Disposition header ignored when a file is included in an embed or object tag
  + CVE-2025-6432: DNS Requests leaked outside of a configured SOCKS proxy
  + CVE-2025-6433: WebAuthn would allow a user to sign a challenge on a webpage with an invalid TLS certificate
  + CVE-2025-6434: HTTPS-Only exception screen lacked anti-clickjacking delay
  + CVE-2025-6435: Save as in Devtools could download files without sanitizing the extension
  + CVE-2025-6436: Memory safety bugs fixed in Firefox 140 and Thunderbird 140

* Wed Jun 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 139.0.2-alt1
- New version.
- Security fixes:
  + CVE-2025-5986: Unsolicited File Download, Disk Space Exhaustion, and Credential Leakage via mailbox:/// Links

* Wed Jun 04 2025 Ajrat Makhmutov <rauty@altlinux.org> 139.0.1-alt1
- New version.
- Put the list of supported architectures to the rpm-macros-thunderbird.

* Sat May 31 2025 Ajrat Makhmutov <rauty@altlinux.org> 139.0-alt1
- New version.
- Fix FTBFS: exclude i586 arch due to idle time limit exceeded.
- Security fixes:
  + CVE-2025-5262: Double-free in libvpx encoder
  + CVE-2025-5263: Error handling for script execution was incorrectly isolated from web content
  + CVE-2025-5264: Potential local code execution in "Copy as cURL" command
  + CVE-2025-5265: Potential local code execution in "Copy as cURL" command
  + CVE-2025-5266: Script element events leaked cross-origin resource status
  + CVE-2025-5270: SNI was sometimes unencrypted
  + CVE-2025-5271: Devtools' preview ignored CSP headers
  + CVE-2025-5267: Clickjacking vulnerability could have led to leaking saved payment card details
  + CVE-2025-5268: Memory safety bugs fixed in Firefox 139, Thunderbird 139, Firefox ESR 128.11, and Thunderbird 128.11
  + CVE-2025-5272: Memory safety bugs fixed in Firefox 139 and Thunderbird 139

* Sat May 24 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0.2-alt1
- New version.
- Security fixes:
  + CVE-2025-4918: Out-of-bounds access when resolving Promise objects
  + CVE-2025-4919: Out-of-bounds access when optimizing linear sums

* Wed May 14 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0.1-alt1
- New version.

* Wed May 07 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0-alt2
- New version.
- Disable debug mode.
- Stop putting commonDialogs.properties into shared memory (closes: 50737).

* Mon May 05 2025 Ajrat Makhmutov <rauty@altlinux.org> 138.0-alt1
- New version.
- Enable building of debug information symbols.
- Build with crash reporter.
- Security fixes:
  + CVE-2025-2817: Privilege escalation in Thunderbird Updater
  + CVE-2025-4082: WebGL shader attribute memory corruption in Thunderbird for macOS
  + CVE-2025-4083: Process isolation bypass using "javascript:" URI links in cross-origin frames
  + CVE-2025-4085: Potential information leakage and privilege escalation in UITour actor
  + CVE-2025-4086: Specially crafted filename could be used to obscure download type
  + CVE-2025-4087: Unsafe attribute access during XPath parsing
  + CVE-2025-4088: Cross-site request forgery via storage access API redirects
  + CVE-2025-4089: Potential local code execution in "copy as cURL" command
  + CVE-2025-4090: Leaked library paths in Thunderbird for Android
  + CVE-2025-4091: Memory safety bugs fixed in Firefox 138, Thunderbird 138, Firefox ESR 128.10, and Thunderbird 128.10
  + CVE-2025-4092: Memory safety bugs fixed in Firefox 138 and Thunderbird 138

* Wed Apr 16 2025 Ajrat Makhmutov <rauty@altlinux.org> 137.0.2-alt1
- New version.
- Remove duplication in the desktop file (closes: 52475).
- Security fixes:
  + CVE-2025-3522: Leak of hashed Window credentials via crafted attachment URL
  + CVE-2025-2830: Information Disclosure of /tmp directory listing
  + CVE-2025-3523: User Interface (UI) Misrepresentation of attachment URL

* Sat Apr 05 2025 Ajrat Makhmutov <rauty@altlinux.org> 137.0.1-alt1
- New version.

* Wed Apr 02 2025 Ajrat Makhmutov <rauty@altlinux.org> 137.0-alt1
- New version.
- Set the MOZ_APP_REMOTINGNAME variable.
- Security fixes:
  + CVE-2025-3028: Use-after-free triggered by XSLTProcessor
  + CVE-2025-3031: JIT optimization bug with different stack slot sizes
  + CVE-2025-3032: Leaking file descriptors from the fork server
  + CVE-2025-3029: URL bar spoofing via non-BMP Unicode characters
  + CVE-2025-3033: Opening local .url files could lead to another file being opened
  + CVE-2025-3030: Memory safety bugs fixed in Firefox 137, Thunderbird 137, Firefox ESR 128.9, and Thunderbird 128.9
  + CVE-2025-3034: Memory safety bugs fixed in Firefox 137 and Thunderbird 137

* Wed Mar 26 2025 Ajrat Makhmutov <rauty@altlinux.org> 136.0.1-alt2
- Fix opening of email attachments in applications running on XWayland.

* Thu Mar 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 136.0.1-alt1
- New version.

* Sat Mar 15 2025 Ajrat Makhmutov <rauty@altlinux.org> 136.0-alt1
- New version.
- Security fixes:
  + CVE-2025-1942: Disclosure of uninitialized memory when .toUpperCase() causes string to get longer
  + CVE-2025-1943: Memory safety bugs fixed in Firefox 136 and Thunderbird 136

* Fri Mar 07 2025 Ajrat Makhmutov <rauty@altlinux.org> 128.8.0-alt1
- New version.
- Security fixes:
  + CVE-2024-43097: Overflow when growing an SkRegion's RunArray
  + CVE-2025-1930: AudioIPC StreamData could trigger a use-after-free in the Browser process
  + CVE-2025-1931: Use-after-free in WebTransportChild
  + CVE-2025-1932: Inconsistent comparator in XSLT sorting led to out-of-bounds access
  + CVE-2025-1933: JIT corruption of WASM i32 return values on 64-bit CPUs
  + CVE-2025-1934: Unexpected GC during RegExp bailout processing
  + CVE-2025-1935: Clickjacking the registerProtocolHandler info-bar
  + CVE-2025-1936: Adding %%00 and a fake extension to a jar: URL changed the interpretation of the contents
  + CVE-2025-1937: Memory safety bugs fixed in Firefox 136, Thunderbird 136, Firefox ESR 115.21, Firefox ESR 128.8, and Thunderbird 128.8
  + CVE-2025-1938: Memory safety bugs fixed in Firefox 136, Thunderbird 136, Firefox ESR 128.8, and Thunderbird 128.8

* Mon Feb 24 2025 Ajrat Makhmutov <rauty@altlinux.org> 128.7.1-alt1
- New version.

* Mon Feb 10 2025 Ajrat Makhmutov <rauty@altlinux.org> 128.7.0-alt1
- New version.
- Security fixes:
  + CVE-2025-1009: Use-after-free in XSLT
  + CVE-2025-1010: Use-after-free in Custom Highlight
  + CVE-2025-1011: A bug in WebAssembly code generation could result in a crash
  + CVE-2025-1012: Use-after-free during concurrent delazification
  + CVE-2024-11704: Potential double-free vulnerability in PKCS#7 decryption handling
  + CVE-2025-1013: Potential opening of private browsing tabs in normal browsing windows
  + CVE-2025-1014: Certificate length was not properly checked
  + CVE-2025-1015: Unsanitized address book fields
  + CVE-2025-0510: Address of e-mail sender can be spoofed by malicious email
  + CVE-2025-1016: Memory safety bugs fixed in Firefox 135, Thunderbird 135, Firefox ESR 115.20, Firefox ESR 128.7, Thunderbird 115.20, and Thunderbird 128.7
  + CVE-2025-1017: Memory safety bugs fixed in Firefox 135, Thunderbird 135, Firefox ESR 128.7, and Thunderbird 128.7

* Thu Jan 09 2025 Ajrat Makhmutov <rauty@altlinux.org> 128.6.0-alt1
- New version.
- Security fixes:
  + CVE-2025-0237: WebChannel APIs susceptible to confused deputy attack
  + CVE-2025-0238: Use-after-free when breaking lines in text
  + CVE-2025-0239: Alt-Svc ALPN validation failure when redirected
  + CVE-2025-0240: Compartment mismatch when parsing JavaScript JSON module
  + CVE-2025-0241: Memory corruption when using JavaScript Text Segmentation
  + CVE-2025-0242: Memory safety bugs fixed in Firefox 134, Thunderbird 134, Firefox ESR 115.19, Firefox ESR 128.6, Thunderbird 115.19, and Thunderbird 128.6
  + CVE-2025-0243: Memory safety bugs fixed in Firefox 134, Thunderbird 134, Firefox ESR 128.6, and Thunderbird 128.6

* Fri Dec 20 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.5.2-alt1
- New version.
- Security fixes:
  + CVE-2024-50336: matrix-js-sdk has insufficient MXC URI validation which could allow client-side path traversal
- Fix FTBFS with python 3.12.8.

* Thu Nov 28 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.5.0-alt1
- New version.
- Security fixes:
  + CVE-2024-11691: Out-of-bounds write in Apple GPU drivers via WebGL
  + CVE-2024-11692: Select list elements could be shown over another site
  + CVE-2024-11693: Download Protections were bypassed by .library-ms files on Windows
  + CVE-2024-11694: CSP Bypass and XSS Exposure via Web Compatibility Shims
  + CVE-2024-11695: URL Bar Spoofing via Manipulated Punycode and Whitespace Characters
  + CVE-2024-11696: Unhandled Exception in Add-on Signature Verification
  + CVE-2024-11697: Improper Keypress Handling in Executable File Confirmation Dialog
  + CVE-2024-11698: Fullscreen Lock-Up When Modal Dialog Interrupts Transition on macOS
  + CVE-2024-11699: Memory safety bugs fixed in Firefox 133, Thunderbird 133, Firefox ESR 128.5, and Thunderbird 128.5

* Tue Nov 26 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.4.4-alt1
- New version.
- Correct the Russian translation (closes: 41249).
- Add the security fix in 128.4.3 changelog.

* Thu Nov 14 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.4.3-alt1
- New version.
- Security fixes:
  + CVE-2024-11159: Potential disclosure of plaintext in OpenPGP encrypted message

* Sat Nov 09 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.4.2-alt1
- New version.

* Wed Oct 30 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.4.0-alt1
- New version.
- Reduce the height of the Create key dialog (closes: 51608).
- Security fixes:
  + CVE-2024-10458: Permission leak via embed or object elements
  + CVE-2024-10459: Use-after-free in layout with accessibility
  + CVE-2024-10460: Confusing display of origin for external protocol handler prompt
  + CVE-2024-10461: XSS due to Content-Disposition being ignored in multipart/x-mixed-replace response
  + CVE-2024-10462: Origin of permission prompt could be spoofed by long URL
  + CVE-2024-10463: Cross origin video frame leak
  + CVE-2024-10464: History interface could have been used to cause a Denial of Service condition in the browser
  + CVE-2024-10465: Clipboard "paste" button persisted across tabs
  + CVE-2024-10466: DOM push subscription message could hang Firefox
  + CVE-2024-10467: Memory safety bugs fixed in Firefox 132, Thunderbird 132, Firefox ESR 128.4, and Thunderbird 128.4

* Wed Oct 23 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.3.3-alt1
- New version.

* Fri Oct 18 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.3.2-alt1
- New version.
- Fix the icon display in the upper left corner.
- Security fixes:
  + CVE-2024-9680: Use-after-free in Animation timeline

* Thu Oct 03 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.3.0-alt1
- New version.
- Add the WM_CLASS setting directly in the app launcher (closes: 51613).
- Security fixes:
  + CVE-2024-9392: Compromised content process can bypass site isolation
  + CVE-2024-9393: Cross-origin access to PDF contents through multipart responses
  + CVE-2024-9394: Cross-origin access to JSON contents through multipart responses
  + CVE-2024-8900: Clipboard write permission bypass
  + CVE-2024-9396: Potential memory corruption may occur when cloning certain objects
  + CVE-2024-9397: Potential directory upload bypass via clickjacking
  + CVE-2024-9398: External protocol handlers could be enumerated via popups
  + CVE-2024-9399: Specially crafted WebTransport requests could lead to denial of service
  + CVE-2024-9400: Potential memory corruption during JIT compilation
  + CVE-2024-9401: Memory safety bugs fixed in Firefox 131, Firefox ESR 115.16, Firefox ESR 128.3, Thunderbird 131, and Thunderbird 128.3
  + CVE-2024-9402: Memory safety bugs fixed in Firefox 131, Firefox ESR 128.3, Thunderbird 131, and Thunderbird 128.3

* Sat Sep 21 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.2.3-alt1
- New version.

* Thu Sep 19 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.2.2-alt1
- New version.

* Tue Sep 17 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.2.1-alt1
- New version.

* Sat Sep 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.2.0-alt1
- New version.
- Security fixes:
  + CVE-2024-8394: Crash when aborting verification of OTR chat
  + CVE-2024-8385: WASM type confusion involving ArrayTypes
  + CVE-2024-8381: Type confusion when looking up a property name in a "with" block
  + CVE-2024-8382: Internal event interfaces were exposed to web content when browser EventHandler listener callbacks ran
  + CVE-2024-8384: Garbage collection could mis-color cross-compartment objects in OOM conditions
  + CVE-2024-8386: SelectElements could be shown over another site if popups are allowed
  + CVE-2024-8387: Memory safety bugs fixed in Firefox 130, Firefox ESR 128.2, and Thunderbird 128.2

* Thu Aug 22 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.1.1-alt1
- New version.

* Wed Aug 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.1.0-alt1
- New version.
- Security fixes:
  + CVE-2024-7518: Fullscreen notification dialog can be obscured by document content
  + CVE-2024-7519: Out of bounds memory access in graphics shared memory handling
  + CVE-2024-7520: Type confusion in WebAssembly
  + CVE-2024-7521: Incomplete WebAssembly exception handing
  + CVE-2024-7522: Out of bounds read in editor component
  + CVE-2024-7525: Missing permission check when creating a StreamFilter
  + CVE-2024-7526: Uninitialized memory used by WebGL
  + CVE-2024-7527: Use-after-free in JavaScript garbage collection
  + CVE-2024-7528: Use-after-free in IndexedDB
  + CVE-2024-7529: Document content could partially obscure security prompts

* Tue Jul 23 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0.1-alt1
- New version.

* Mon Jul 22 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0-alt2
- Merge thunderbird-wayland to thunderbird.
- Enforce window name to associate icon and title with window.

* Fri Jul 19 2024 Ajrat Makhmutov <rauty@altlinux.org> 128.0-alt1
- New version.
- Security fixes:
  + CVE-2024-3852: GetBoundName in the JIT returned the wrong object
  + CVE-2024-3854: Out-of-bounds-read after mis-optimized switch statement
  + CVE-2024-3857: Incorrect JITting of arguments led to use-after-free during garbage collection
  + CVE-2024-2609: Permission prompt input delay could expire when not in focus
  + CVE-2024-3859: Integer-overflow led to out-of-bounds-read in the OpenType sanitizer
  + CVE-2024-3861: Potential use-after-free due to AlignedBuffer self-move
  + CVE-2024-3863: Download Protections were bypassed by .xrm-ms files on Windows
  + CVE-2024-3302: Denial of Service using HTTP/2 CONTINUATION frames
  + CVE-2024-3864: Memory safety bug fixed in Firefox 125, Firefox ESR 115.10, and Thunderbird 115.10
  + CVE-2024-4367: Arbitrary JavaScript execution in PDF.js
  + CVE-2024-4767: IndexedDB files retained in private browsing mode
  + CVE-2024-4768: Potential permissions request bypass via clickjacking
  + CVE-2024-4769: Cross-origin responses could be distinguished between script and non-script content-types
  + CVE-2024-4770: Use-after-free could occur when printing to PDF
  + CVE-2024-4777: Memory safety bugs fixed in Firefox 126, Firefox ESR 115.11, and Thunderbird 115.11
  + CVE-2024-5702: Use-after-free in networking
  + CVE-2024-5688: Use-after-free in JavaScript object transplant
  + CVE-2024-5690: External protocol handlers leaked by timing attack
  + CVE-2024-5691: Sandboxed iframes were able to bypass sandbox restrictions to open a new window
  + CVE-2024-5692: Bypass of file name restrictions during saving
  + CVE-2024-5693: Cross-Origin Image leak via Offscreen Canvas
  + CVE-2024-5696: Memory Corruption in Text Fragments
  + CVE-2024-5700: Memory safety bugs fixed in Firefox 127, Firefox ESR 115.12, and Thunderbird 115.12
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
  + CVE-2024-6604: Memory safety bugs fixed in Firefox 128, Firefox ESR 115.13, Thunderbird 128, and Thunderbird 115.13
  + CVE-2024-6615: Memory safety bugs fixed in Firefox 128 and Thunderbird 128

* Wed Apr 03 2024 Pavel Vasenkov <pav@altlinux.org> 115.9.0-alt1
- New version.
- Security fixes:
  + CVE-2024-0743 Crash in NSS TLS method
  + CVE-2024-2605 Windows Error Reporter could be used as a Sandbox escape vector
  + CVE-2024-2607 JIT code failed to save return registers on Armv7-A
  + CVE-2024-2608 Integer overflow could have led to out of bounds write
  + CVE-2024-2616 Improve handling of out-of-memory conditions in ICU
  + CVE-2023-5388 NSS susceptible to timing attack against RSA decryption
  + CVE-2024-2610 Improper handling of html and body tags enabled CSP nonce leakage
  + CVE-2024-2611 Clickjacking vulnerability could have led to a user accidentally granting permissions
  + CVE-2024-2612 Self referencing object could have potentially led to a use-after-free
  + CVE-2024-2614 Memory safety bugs fixed in Firefox 124, Firefox ESR 115.9, and Thunderbird 115.9

* Tue Mar 12 2024 Pavel Vasenkov <pav@altlinux.org> 115.8.1-alt1
- New version.
- Security fixes:
  + CVE-2024-1936 Leaking of encrypted email subjects to other conversations

* Mon Mar 11 2024 Andrey Cherepanov <cas@altlinux.org> 115.8.0-alt3
- Use maximize icon for mail window too (ALT #49606).

* Thu Mar 07 2024 Andrey Cherepanov <cas@altlinux.org> 115.8.0-alt2
- Use maximize icon for CSD restore button missing in some themes (ALT #49606).

* Sat Feb 24 2024 Pavel Vasenkov <pav@altlinux.org> 115.8.0-alt1
- New version.
- Security fixes:
  + CVE-2024-1546 Out-of-bounds memory read in networking channels
  + CVE-2024-1547 Alert dialog could have been spoofed on another site
  + CVE-2024-1548 Fullscreen Notification could have been hidden by select element
  + CVE-2024-1549 Custom cursor could obscure the permission dialog
  + CVE-2024-1550 Mouse cursor re-positioned unexpectedly could have led to unintended permission grants
  + CVE-2024-1551 Multipart HTTP Responses would accept the Set-Cookie header in response parts
  + CVE-2024-1552 Incorrect code generation on 32-bit ARM devices
  + CVE-2024-1553 Memory safety bugs fixed in Firefox 123, Firefox ESR 115.8, and Thunderbird 115.8

* Sun Feb 04 2024 Pavel Vasenkov <pav@altlinux.org> 115.7.0-alt1
- New version.
- Security fixes:
  + CVE-2024-0741 Out of bounds write in ANGLE
  + CVE-2024-0742 Failure to update user input timestamp
  + CVE-2024-0746 Crash when listing printers on Linux
  + CVE-2024-0747 Bypass of Content Security Policy when directive unsafe-inline was set
  + CVE-2024-0749 Phishing site popup could show local origin in address bar
  + CVE-2024-0750 Potential permissions request bypass via clickjacking
  + CVE-2024-0751 Privilege escalation through devtools
  + CVE-2024-0753 HSTS policy on subdomain could bypass policy of upper domain
  + CVE-2024-0755 Memory safety bugs fixed in Firefox 122, Firefox ESR 115.7, and Thunderbird 115.7

* Sun Feb 04 2024 Grigory Ustinov <grenka@altlinux.org> 115.6.0-alt2
- Fixed building with python3.12.

* Thu Dec 21 2023 Pavel Vasenkov <pav@altlinux.org> 115.6.0-alt1
- New version.
- Security fixes:
  + CVE-2023-50762 Truncated signed text was shown with a valid OpenPGP signature
  + CVE-2023-50761 S/MIME signature accepted despite mismatching message date
  + CVE-2023-6856 Heap-buffer-overflow affecting WebGL DrawElementsInstanced method with Mesa VM driver
  + CVE-2023-6857 Symlinks may resolve to smaller than expected buffers
  + CVE-2023-6858 Heap buffer overflow in nsTextFragment
  + CVE-2023-6859 Use-after-free in PR_GetIdentitiesLayer
  + CVE-2023-6860 Potential sandbox escape due to VideoBridge lack of texture validation
  + CVE-2023-6861 Heap buffer overflow affected nsWindow::PickerOpen(void) in headless mode
  + CVE-2023-6862 Use-after-free in nsDNSService
  + CVE-2023-6863 Undefined behavior in ShutdownObserver()

* Thu Nov 23 2023 Pavel Vasenkov <pav@altlinux.org> 115.5.0-alt1
- New version.
- Security fixes:
  + CVE-2023-6204 Out-of-bound memory access in WebGL2 blitFramebuffer
  + CVE-2023-6205 Use-after-free in MessagePort::Entangled
  + CVE-2023-6206 Clickjacking permission prompts using the fullscreen transition
  + CVE-2023-6207 Use-after-free in ReadableByteStreamQueueEntry::Buffer
  + CVE-2023-6208 Using Selection API would copy contents into X11 primary selection.
  + CVE-2023-6209 Incorrect parsing of relative URLs starting with "///"
  + CVE-2023-6212 Memory safety bugs fixed in Firefox 120, Firefox ESR 115.5, and Thunderbird 115.5

* Wed Nov 01 2023 Pavel Vasenkov <pav@altlinux.org> 115.4.1-alt1
- New version.
- Security fixes:
  + CVE-2023-5721 Queued up rendering could have allowed websites to clickjack
  + CVE-2023-5732 Address bar spoofing via bidirectional characters
  + CVE-2023-5724 Large WebGL draw could have led to a crash
  + CVE-2023-5725 WebExtensions could open arbitrary URLs
  + CVE-2023-5726 Full screen notification obscured by file open dialog on macOS
  + CVE-2023-5727 Download Protections were bypassed by .msix, .msixbundle, .appx, and .appxbundle files on Windows
  + CVE-2023-5728 Improper object tracking during GC in the JavaScript engine could have led to a crash.
  + CVE-2023-5730 Memory safety bugs fixed in Firefox 119, Firefox ESR 115.4, and Thunderbird 115.4.1

* Mon Oct 16 2023 Pavel Vasenkov <pav@altlinux.org> 115.3.1-alt2
- Fix check dependencies error for GLIBC_PRIVATE

* Fri Oct 06 2023 Pavel Vasenkov <pav@altlinux.org> 115.3.1-alt1
- New version.
- Security fixes:
  + CVE-2023-5168 Out-of-bounds write in FilterNodeD2D1
  + CVE-2023-5169 Out-of-bounds write in PathOps
  + CVE-2023-5171 Use-after-free in Ion Compiler
  + CVE-2023-5174 Double-free in process spawning on Windows
  + CVE-2023-5176 Memory safety bugs fixed in Firefox 118, Firefox ESR 115.3, and Thunderbird 115.3
  + CVE-2023-5217 Heap buffer overflow in libvpx

* Wed Sep 27 2023 Alexey Sheplyakov <asheplyakov@altlinux.org> 115.2.2-alt2
- Support LoongArch architecture (lp64d ABI).

* Thu Sep 14 2023 Pavel Vasenkov <pav@altlinux.org> 115.2.2-alt1
- New version.
- Security fixes:
  + CVE-2023-3600 Use-after-free in workers
  + CVE-2023-3417 File Extension Spoofing using the Text Direction Override Character
  + CVE-2023-4045 Offscreen Canvas could have bypassed cross-origin restrictions
  + CVE-2023-4046 Incorrect value used during WASM compilation
  + CVE-2023-4047 Potential permissions request bypass via clickjacking
  + CVE-2023-4048 Crash in DOMParser due to out-of-memory conditions
  + CVE-2023-4049 Fix potential race conditions when releasing platform objects
  + CVE-2023-4050 Stack buffer overflow in StorageManager
  + CVE-2023-4052 File deletion and privilege escalation through Firefox uninstaller
  + CVE-2023-4054 Lack of warning when opening appref-ms files
  + CVE-2023-4055 Cookie jar overflow caused unexpected cookie jar state
  + CVE-2023-4056 Memory safety bugs fixed in Firefox 116, Firefox ESR 115.1, Firefox ESR 102.14, Thunderbird 115.1, and Thunderbird 102.14
  + CVE-2023-4057 Memory safety bugs fixed in Firefox 116, Firefox ESR 115.1, and Thunderbird 115.1
  + CVE-2023-4573 Memory corruption in IPC CanvasTranslator
  + CVE-2023-4574 Memory corruption in IPC ColorPickerShownCallback
  + CVE-2023-4575 Memory corruption in IPC FilePickerShownCallback
  + CVE-2023-4576 Integer Overflow in RecordedSourceSurfaceCreation
  + CVE-2023-4577 Memory corruption in JIT UpdateRegExpStatics
  + CVE-2023-4051 Full screen notification obscured by file open dialog
  + CVE-2023-4578 Error reporting methods in SpiderMonkey could have triggered an Out of Memory Exception
  + CVE-2023-4053 Full screen notification obscured by external program
  + CVE-2023-4580 Push notifications saved to disk unencrypted
  + CVE-2023-4581 XLL file extensions were downloadable without warnings
  + CVE-2023-4582 Buffer Overflow in WebGL glGetProgramiv
  + CVE-2023-4583 Browsing Context potentially not cleared when closing Private Window
  + CVE-2023-4584 Memory safety bugs fixed in Firefox 117, Firefox ESR 102.15, Firefox ESR 115.2, Thunderbird 102.15, and Thunderbird 115.2
  + CVE-2023-4585 Memory safety bugs fixed in Firefox 117, Firefox ESR 115.2, and Thunderbird 115.2
  + CVE-2023-4863 Heap buffer overflow in libwebp

* Tue Jun 27 2023 Pavel Vasenkov <pav@altlinux.org> 102.12.0-alt2
- Fixes: Unstable name collisions
         Build failure with GCC 13

* Wed Jun 14 2023 Pavel Vasenkov <pav@altlinux.org> 102.12.0-alt1
- New version.
- Security fixes:
  + CVE-2023-34414 Click-jacking certificate exceptions through rendering lag
  + CVE-2023-34416 Memory safety bugs fixed in Thunderbird 102.12

* Wed May 17 2023 Pavel Vasenkov <pav@altlinux.org> 102.11.0-alt1
- New version.
- Security fixes:
  + CVE-2023-32205 Browser prompts could have been obscured by popups
  + CVE-2023-32206 Crash in RLBox Expat driver
  + CVE-2023-32207 Potential permissions request bypass via clickjacking
  + CVE-2023-32211 Content process crash due to invalid wasm code
  + CVE-2023-32212 Potential spoof due to obscured address bar
  + CVE-2023-32213 Potential memory corruption in FileReader::DoReadData()
  + CVE-2023-32214 Potential DoS via exposed protocol handlers
  + CVE-2023-32215 Memory safety bugs fixed in Thunderbird 102.11

* Wed Apr 19 2023 Pavel Vasenkov <pav@altlinux.org> 102.10.0-alt1
- New version.
- Security fixes:
  + CVE-2023-29531 Out-of-bound memory access in WebGL on macOS
  + CVE-2023-29532 Mozilla Maintenance Service Write-lock bypass
  + CVE-2023-29533 Fullscreen notification obscured
  + CVE-2023-1999 Double-free in libwebp
  + CVE-2023-29535 Potential Memory Corruption following Garbage Collector compaction
  + CVE-2023-29536 Invalid free from JavaScript code
  + CVE-2023-0547 Revocation status of S/Mime recipient certificates was not checked
  + CVE-2023-29479 Hang when processing certain OpenPGP messages
  + CVE-2023-29539 Content-Disposition filename truncation leads to Reflected File Download
  + CVE-2023-29541 Files with malicious extensions could have been downloaded unsafely on Linux
  + CVE-2023-29542 Bypass of file download extension restrictions
  + CVE-2023-29545 Windows Save As dialog resolved environment variables
  + CVE-2023-1945 Memory Corruption in Safe Browsing Code
  + CVE-2023-29548 Incorrect optimization result on ARM64
  + CVE-2023-29550 Memory safety bugs fixed in Thunderbird 102.10

* Wed Mar 22 2023 Pavel Vasenkov <pav@altlinux.org> 102.9.0-alt1
- New version.
- Security fixes:
  + CVE-2023-25751 Incorrect code generation during JIT compilation
  + CVE-2023-28164 URL being dragged from a removed cross-origin iframe into the same tab triggered navigation
  + CVE-2023-28162 Invalid downcast in Worklets
  + CVE-2023-25752 Potential out-of-bounds when accessing throttled streams
  + CVE-2023-28163 Windows Save As dialog resolved environment variables
  + CVE-2023-28176 Memory safety bugs fixed in Thunderbird 102.9

* Tue Feb 28 2023 Pavel Vasenkov <pav@altlinux.org> 102.8.0-alt1
- New version.
- Security fixes:
  + CVE-2023-0616 User Interface lockup with messages combining S/MIME and OpenPGP
  + CVE-2023-25728 Content security policy leak in violation reports using iframes
  + CVE-2023-25730 Screen hijack via browser fullscreen mode
  + CVE-2023-0767 Arbitrary memory write via PKCS 12 in NSS
  + CVE-2023-25735 Potential use-after-free from compartment mismatch in SpiderMonkey
  + CVE-2023-25737 Invalid downcast in SVGUtils::SetupStrokeGeometry
  + CVE-2023-25738 Printing on Windows could potentially crash Thunderbird with some device drivers
  + CVE-2023-25739 Use-after-free in mozilla::dom::ScriptLoadContext::~ScriptLoadContext
  + CVE-2023-25729 Extensions could have opened external schemes without user knowledge
  + CVE-2023-25732 Out of bounds memory write from EncodeInputStream
  + CVE-2023-25734 Opening local .url files could cause unexpected network loads
  + CVE-2023-25742 Web Crypto ImportKey crashes tab
  + CVE-2023-25746 Memory safety bugs fixed in Thunderbird 102.8

* Fri Feb 03 2023 Pavel Vasenkov <pav@altlinux.org> 102.7.1-alt1
- New version.
- Security fixes:
  + CVE-2023-0430 Revocation status of S/Mime signature certificates was not checked

* Tue Jan 24 2023 Pavel Vasenkov <pav@altlinux.org> 102.7.0-alt1
- New version.
- Security fixes:
  + CVE-2022-46871 libusrsctp library out of date
  + CVE-2023-23598 Arbitrary file read from GTK drag and drop on Linux
  + CVE-2023-23599 Malicious command could be hidden in devtools output on Windows
  + CVE-2023-23601 URL being dragged from cross-origin iframe into same tab triggers navigation
  + CVE-2023-23602 Content Security Policy wasn't being correctly applied to WebSockets in WebWorkers
  + CVE-2022-46877 Fullscreen notification bypass
  + CVE-2023-23603 Calls to <code>console.log</code> allowed bypasing Content Security Policy via format directive
  + CVE-2023-23605 Memory safety bugs fixed in Thunderbird 102.7

* Fri Dec 23 2022 Pavel Vasenkov <pav@altlinux.org> 102.6.1-alt1
- New version.
- Security fixes:
  + CVE-2022-46874 Drag and Dropped Filenames could have been truncated to malicious extensions

* Fri Dec 16 2022 Pavel Vasenkov <pav@altlinux.org> 102.6.0-alt1
- New version.
- Security fixes:
  + CVE-2022-46880 Use-after-free in WebGL
  + CVE-2022-46872 Arbitrary file read from a compromised content process
  + CVE-2022-46881 Memory corruption in WebGL
  + CVE-2022-46874 Drag and Dropped Filenames could have been truncated to malicious extensions
  + CVE-2022-46875 Download Protections were bypassed by .atloc and .ftploc files on Mac OS
  + CVE-2022-46882 Use-after-free in WebGL
  + CVE-2022-46878 Memory safety bugs fixed in Thunderbird 102.6

* Mon Dec 05 2022 Pavel Vasenkov <pav@altlinux.org> 102.5.1-alt1
- New version.
- Security fixes:
  + CVE-2022-45414 Quoting from an HTML email with certain tags will trigger network requests and load remote content, regardless of a configuration

* Wed Nov 16 2022 Pavel Vasenkov <pav@altlinux.org> 102.5.0-alt1
- New version.
- Security fixes:
  + CVE-2022-45403 Service Workers might have learned size of cross-origin media files
  + CVE-2022-45404 Fullscreen notification bypass
  + CVE-2022-45405 Use-after-free in InputStream implementation
  + CVE-2022-45406 Use-after-free of a JavaScript Realm
  + CVE-2022-45408 Fullscreen notification bypass via windowName
  + CVE-2022-45409 Use-after-free in Garbage Collection
  + CVE-2022-45410 ServiceWorker-intercepted requests bypassed SameSite cookie policy
  + CVE-2022-45411 Cross-Site Tracing was possible via non-standard override headers
  + CVE-2022-45412 Symlinks may resolve to partially uninitialized buffers
  + CVE-2022-45416 Keystroke Side-Channel Leakage
  + CVE-2022-45418 Custom mouse cursor could have been drawn over browser UI
  + CVE-2022-45420 Iframe contents could be rendered outside the iframe
  + CVE-2022-45421 Memory safety bugs fixed in Thunderbird 102.5

* Fri Nov 11 2022 Pavel Vasenkov <pav@altlinux.org> 102.4.2-alt1
- New version.

* Mon Oct 24 2022 Pavel Vasenkov <pav@altlinux.org> 102.4.0-alt1
- New version.

* Mon Oct 10 2022 Pavel Vasenkov <pav@altlinux.org> 102.3.2-alt1
- New version.

* Mon Oct 10 2022 Pavel Vasenkov <pav@altlinux.org> 102.3.1-alt1
- New version.
- Security fixes:
  + CVE-2022-39249 Matrix SDK bundled with Thunderbird vulnerable to an impersonation attack by malicious server administrators
  + CVE-2022-39250 Matrix SDK bundled with Thunderbird vulnerable to a device verification attack
  + CVE-2022-39251 Matrix SDK bundled with Thunderbird vulnerable to an impersonation attack
  + CVE-2022-39236 Matrix SDK bundled with Thunderbird vulnerable to a data corruption issue

* Sun Oct 09 2022 Pavel Vasenkov <pav@altlinux.org> 102.3.0-alt1
- New version.
- Security fixes:
  + CVE-2022-3266 Out of bounds read when decoding H264
  + CVE-2022-40959 Bypassing FeaturePolicy restrictions on transient pages
  + CVE-2022-40960 Data-race when parsing non-UTF-8 URLs in threads
  + CVE-2022-40958 Bypassing Secure Context restriction for cookies with __Host and __Secure prefix
  + CVE-2022-40956 Content-Security-Policy base-uri bypass
  + CVE-2022-40957 Incoherent instruction cache when building WASM on ARM64
  + CVE-2022-3155 Attachment files saved to disk on macOS could be executed without warning
  + CVE-2022-40962 Memory safety bugs fixed in Thunderbird 102.3

* Tue Sep 06 2022 Pavel Vasenkov <pav@altlinux.org> 102.2.1-alt1
- New version.
- Security fixes:
  + CVE-2022-3033 Leaking of sensitive information when composing a response to an HTML email with a META refresh tag
  + CVE-2022-3032 Remote content specified in an HTML document that was nested inside an iframe's srcdoc attribute was not blocked
  + CVE-2022-3034 An iframe element in an HTML email could trigger a network request
  + CVE-2022-36059 Matrix SDK bundled with Thunderbird vulnerable to denial-of-service attack

* Wed Aug 24 2022 Pavel Vasenkov <pav@altlinux.org> 102.2.0-alt1
- New version.
- Security fixes:
  + CVE-2022-38472 Address bar spoofing via XSLT error handling
  + CVE-2022-38473 Cross-origin XSLT Documents would have inherited the parent's permissions
  + CVE-2022-38476 Data race and potential use-after-free in PK11_ChangePW
  + CVE-2022-38477 Memory safety bugs fixed in Thunderbird 102.2
  + CVE-2022-38478 Memory safety bugs fixed in Thunderbird 102.2, and Thunderbird 91.13

* Mon Aug 01 2022 Pavel Vasenkov <pav@altlinux.org> 102.1.0-alt1
- New version.
- Security fixes:
  + CVE-2022-36319 Mouse Position spoofing with CSS transforms
  + CVE-2022-36318 Directory indexes for bundled resources reflected URL parameters
  + CVE-2022-36314 Opening local <code>.lnk</code> files could cause unexpected network loads
  + CVE-2022-2505 Memory safety bugs fixed in Thunderbird 102.1

* Wed Jun 29 2022 Pavel Vasenkov <pav@altlinux.org> 102.0-alt1
- New version.
- Security fixes:
  + CVE-2022-34479 A popup window could be resized in a way to overlay the address bar with web content
  + CVE-2022-34470 Use-after-free in nsSHistory
  + CVE-2022-34468 CSP sandbox header without `allow-scripts` can be bypassed via retargeted javascript: URI
  + CVE-2022-2226 An email with a mismatching OpenPGP signature date was accepted as valid
  + CVE-2022-34481 Potential integer overflow in ReplaceElementsAt
  + CVE-2022-31744 CSP bypass enabling stylesheet injection
  + CVE-2022-34472 Unavailable PAC file resulted in OCSP requests being blocked
  + CVE-2022-34478 Microsoft protocols can be attacked if a user accepts a prompt
  + CVE-2022-2200 Undesired attributes could be set as part of prototype pollution
  + CVE-2022-34484 Memory safety bugs fixed in Thunderbird 91.11 and Thunderbird 102

* Fri Jun 03 2022 Pavel Vasenkov <pav@altlinux.org> 91.10.0-alt1
- New version.
- Security fixes:
  + CVE-2022-31736 Cross-Origin resource's length leaked
  + CVE-2022-31737 Heap buffer overflow in WebGL
  + CVE-2022-31738 Browser window spoof using fullscreen mode
  + CVE-2022-31739 Attacker-influenced path traversal when saving downloaded files
  + CVE-2022-31740 Register allocation problem in WASM on arm64
  + CVE-2022-31741 Uninitialized variable leads to invalid memory read
  + CVE-2022-1834 Braille space character caused incorrect sender email to be shown for a digitally signed email
  + CVE-2022-31742 Querying a WebAuthn token with a large number of allowCredential entries may have leaked cross-origin information
  + CVE-2022-31747 Memory safety bugs fixed in Thunderbird 91.10

* Sat May 21 2022 Pavel Vasenkov <pav@altlinux.org> 91.9.1-alt1
- New version.
- Security fixes:
  + CVE-2022-1802 Prototype pollution in Top-Level Await implementation
  + CVE-2022-1529 Untrusted input used in JavaScript object indexing, leading to prototype pollution

* Wed May 04 2022 Pavel Vasenkov <pav@altlinux.org> 91.9.0-alt1
- New version.
- Security fixes:
  + CVE-2022-1520 Incorrect security status shown after viewing an attached email
  + CVE-2022-29914 Fullscreen notification bypass using popups
  + CVE-2022-29909 Bypassing permission prompt in nested browsing contexts
  + CVE-2022-29916 Leaking browser history with CSS variables
  + CVE-2022-29911 iframe sandbox bypass
  + CVE-2022-29912 Reader mode bypassed SameSite cookies
  + CVE-2022-29913 Speech Synthesis feature not properly disabled
  + CVE-2022-29917 Memory safety bugs fixed in Thunderbird 91.9

* Mon Apr 25 2022 Pavel Vasenkov <pav@altlinux.org> 91.8.1-alt1
- New version.

* Wed Apr 06 2022 Pavel Vasenkov <pav@altlinux.org> 91.8.0-alt1
- New version.
- Security fixes:
  + CVE-2022-1097 Use-after-free in NSSToken objects
  + CVE-2022-28281 Out of bounds write due to unexpected WebAuthN Extensions
  + CVE-2022-1197 OpenPGP revocation information was ignored
  + CVE-2022-1196 Use-after-free after VR Process destruction
  + CVE-2022-28282 Use-after-free in DocumentL10n::TranslateDocument
  + CVE-2022-28285 Incorrect AliasSet used in JIT Codegen
  + CVE-2022-28286 iframe contents could be rendered outside the border
  + CVE-2022-24713 Denial of Service via complex regular expressions
  + CVE-2022-28289 Memory safety bugs fixed in Thunderbird 91.8

* Sun Mar 13 2022 Pavel Vasenkov <pav@altlinux.org> 91.7.0-alt1
- New version.
- Security fixes:
  + CVE-2022-26383 Browser window spoof using fullscreen mode
  + CVE-2022-26384 iframe allow-scripts sandbox bypass
  + CVE-2022-26387 Time-of-check time-of-use bug when verifying add-on signatures
  + CVE-2022-26381 Use-after-free in text reflows
  + CVE-2022-26386 Temporary files downloaded to /tmp and accessible by other local users

* Tue Mar 08 2022 Pavel Vasenkov <pav@altlinux.org> 91.6.2-alt1
- New version.
- Security fixes:
  + CVE-2022-26485 Use-after-free in XSLT parameter processing
  + CVE-2022-26486 Use-after-free in WebGPU IPC Framework

* Sat Feb 12 2022 Pavel Vasenkov <pav@altlinux.org> 91.6.0-alt1
- New version.
- Security fixes:
  + CVE-2022-22753 Privilege Escalation to SYSTEM on Windows via Maintenance Service
  + CVE-2022-22754 Extensions could have bypassed permission confirmation during update
  + CVE-2022-22756 Drag and dropping an image could have resulted in the dropped object being an executable
  + CVE-2022-22759 Sandboxed iframes could have executed script if the parent appended elements
  + CVE-2022-22760 Cross-Origin responses could be distinguished between script and non-script content-types
  + CVE-2022-22761 frame-ancestors Content Security Policy directive was not enforced for framed extension pages
  + CVE-2022-22763 Script Execution during invalid object state
  + CVE-2022-22764 Memory safety bugs fixed in Thunderbird 91.6

* Tue Jan 25 2022 Pavel Vasenkov <pav@altlinux.org> 91.5.1-alt1
- New version.

* Wed Jan 12 2022 Andrey Cherepanov <cas@altlinux.org> 91.5.0-alt1
- New version.
- Security fixes:
  + CVE-2022-22746 Calling into reportValidity could have lead to fullscreen window spoof
  + CVE-2022-22743 Browser window spoof using fullscreen mode
  + CVE-2022-22742 Out-of-bounds memory access when inserting text in edit mode
  + CVE-2022-22741 Browser window spoof using fullscreen mode
  + CVE-2022-22740 Use-after-free of ChannelEventQueue::mOwner
  + CVE-2022-22738 Heap-buffer-overflow in blendGaussianBlur
  + CVE-2022-22737 Race condition when playing audio files
  + CVE-2021-4140 Iframe sandbox bypass with XSLT
  + CVE-2022-22748 Spoofed origin on external protocol launch dialog
  + CVE-2022-22745 Leaking cross-origin URLs through securitypolicyviolation event
  + CVE-2022-22744 The 'Copy as curl' feature in DevTools did not fully escape website-controlled data, potentially leading to command injection
  + CVE-2022-22747 Crash when handling empty pkcs7 sequence
  + CVE-2022-22739 Missing throttling on external protocol launch dialog
  + CVE-2022-22751 Memory safety bugs fixed in Thunderbird 91.5

* Tue Dec 21 2021 Andrey Cherepanov <cas@altlinux.org> 91.4.1-alt1
- New version.
- Security fixes:
  + CVE-2021-4126 OpenPGP signature status doesn't consider additional message content
  + CVE-2021-44538 Matrix chat library libolm bundled with Thunderbird vulnerable to a buffer overflow

* Fri Dec 10 2021 Andrey Cherepanov <cas@altlinux.org> 91.4.0-alt1
- New version.
- Security fixes:
  + CVE-2021-43536 URL leakage when navigating while executing asynchronous function
  + CVE-2021-43537 Heap buffer overflow when using structured clone
  + CVE-2021-43538 Missing fullscreen and pointer lock notification when requesting both
  + CVE-2021-43539 GC rooting failure when calling wasm instance methods
  + CVE-2021-43541 External protocol handler parameters were unescaped
  + CVE-2021-43542 XMLHttpRequest error codes could have leaked the existence of an external protocol handler
  + CVE-2021-43543 Bypass of CSP sandbox directive when embedding
  + CVE-2021-43545 Denial of Service when using the Location API in a loop
  + CVE-2021-43546 Cursor spoofing could overlay user interface when native cursor is zoomed
  + CVE-2021-43528 JavaScript unexpectedly enabled for the composition area

* Fri Nov 19 2021 Andrey Cherepanov <cas@altlinux.org> 91.3.2-alt1
- New version.

* Mon Nov 15 2021 Andrey Cherepanov <cas@altlinux.org> 91.3.1-alt1
- New version.

* Wed Nov 03 2021 Andrey Cherepanov <cas@altlinux.org> 91.3.0-alt1
- New version.
- Security fixes:
  + CVE-2021-38503 iframe sandbox rules did not apply to XSLT stylesheets
  + CVE-2021-38504 Use-after-free in file picker dialog
  + CVE-2021-38505 Windows 10 Cloud Clipboard may have recorded sensitive user data
  + CVE-2021-38506 Thunderbird could be coaxed into going into fullscreen mode without notification or warning
  + CVE-2021-38507 Opportunistic Encryption in HTTP2 could be used to bypass the Same-Origin-Policy on services hosted on other ports
  + CVE-2021-38508 Permission Prompt could be overlaid, resulting in user confusion and potential spoofing
  + CVE-2021-38509 Javascript alert box could have been spoofed onto an arbitrary domain
  + CVE-2021-38510 Download Protections were bypassed by .inetloc files on Mac OS
- Disable telemetry by default.

* Fri Oct 22 2021 Andrey Cherepanov <cas@altlinux.org> 91.2.1-alt1
- New version.
- Security fixes:
  + CVE-2021-38502 Downgrade attack on SMTP STARTTLS connections
  + CVE-2021-38496 Use-after-free in MessageTask
  + CVE-2021-38497 Validation message could have been overlaid on another origin
  + CVE-2021-38498 Use-after-free of nsLanguageAtomService object
  + CVE-2021-32810 Data race in crossbeam-deque
  + CVE-2021-38500 Memory safety bugs fixed in Thunderbird 91.2
  + CVE-2021-38501 Memory safety bugs fixed in Thunderbird 91.2

* Wed Oct 06 2021 Andrey Cherepanov <cas@altlinux.org> 91.2.0-alt1
- New version.

* Tue Sep 28 2021 Andrey Cherepanov <cas@altlinux.org> 91.1.2-alt1
- New version.

* Wed Sep 22 2021 Andrey Cherepanov <cas@altlinux.org> 91.1.1-alt1
- New version.

* Mon Sep 13 2021 Andrey Cherepanov <cas@altlinux.org> 91.1.0-alt2
- Fix unreadable text in chat (ALT #40907).

* Wed Sep 08 2021 Andrey Cherepanov <cas@altlinux.org> 91.1.0-alt1
- New version.
- Security fixes:
  + CVE-2021-38492 Navigating to `mk:` URL scheme could load Internet Explorer
  + CVE-2021-38495 Memory safety bugs fixed in Thunderbird 91.1

* Fri Aug 27 2021 Andrey Cherepanov <cas@altlinux.org> 91.0.3-alt1
- New version.

* Mon Aug 23 2021 Andrey Cherepanov <cas@altlinux.org> 91.0.2-alt1
- New version.
- Build using LLVM 12.0.
- Do not build for armh.
- Security fixes in 91.0.1:
  + CVE-2021-29991 Header Splitting possible with HTTP/3 Responses

* Tue Aug 17 2021 Andrey Cherepanov <cas@altlinux.org> 91.0.1-alt1
- New version.

* Thu Aug 12 2021 Andrey Cherepanov <cas@altlinux.org> 91.0-alt1
- New version.
- Security fixes:
  + CVE-2021-29986 Race condition when resolving DNS names could have led to memory corruption
  + CVE-2021-29981 Live range splitting could have led to conflicting assignments in the JIT
  + CVE-2021-29988 Memory corruption as a result of incorrect style treatment
  + CVE-2021-29984 Incorrect instruction reordering during JIT optimization
  + CVE-2021-29980 Uninitialized memory in a canvas object could have led to memory corruption
  + CVE-2021-29987 Users could have been tricked into accepting unwanted permissions on Linux
  + CVE-2021-29985 Use-after-free media channels
  + CVE-2021-29982 Single bit data leak due to incorrect JIT optimization and type confusion
  + CVE-2021-29989 Memory safety bugs fixed in Thunderbird 91
- Remove deprecated packages like google-calendar.

* Tue Aug 10 2021 Andrey Cherepanov <cas@altlinux.org> 78.13.0-alt1
- New version (78.13.0).
- Security fixes:
  + CVE-2021-29986 Race condition when resolving DNS names could have led to memory corruption
  + CVE-2021-29988 Memory corruption as a result of incorrect style treatment
  + CVE-2021-29984 Incorrect instruction reordering during JIT optimization
  + CVE-2021-29980 Uninitialized memory in a canvas object could have led to memory corruption
  + CVE-2021-29985 Use-after-free media channels
  + CVE-2021-29989 Memory safety bugs fixed in Thunderbird 78.13

* Wed Jul 14 2021 Andrey Cherepanov <cas@altlinux.org> 78.12.0-alt1
- New version (78.12.0).
- Security fixes:
  + CVE-2021-29969 IMAP server responses sent by a MITM prior to STARTTLS could be processed
  + CVE-2021-29970 Use-after-free in accessibility features of a document
  + CVE-2021-30547 Out of bounds write in ANGLE
  + CVE-2021-29976 Memory safety bugs fixed in Thunderbird 78.12
- Completely remove build external enigmail.

* Thu Jun 03 2021 Andrey Cherepanov <cas@altlinux.org> 78.11.0-alt1
- New version (78.11.0).
- Security fixes:
  + CVE-2021-29964 Out of bounds-read when parsing a `WM_COPYDATA` message
  + CVE-2021-29967 Memory safety bugs fixed in Thunderbird 78.11

* Tue May 18 2021 Andrey Cherepanov <cas@altlinux.org> 78.10.2-alt1
- New version (78.10.2).
- Security fixes:
  + CVE-2021-29957 Partial protection of inline OpenPGP message not indicated
  + CVE-2021-29956 Thunderbird stored OpenPGP secret keys without master password protection

* Wed May 05 2021 Andrey Cherepanov <cas@altlinux.org> 78.10.1-alt1
- New version (78.10.1).
- Security fixes:
  + CVE-2021-29951 Thunderbird Maintenance Service could have been started or stopped by domain users
- Do not build for ppc64le.

* Mon Apr 26 2021 Andrey Cherepanov <cas@altlinux.org> 78.10.0-alt1
- New version (78.10.0).
- Security fixes:
  + CVE-2021-23994 Out of bound write due to lazy initialization
  + CVE-2021-23995 Use-after-free in Responsive Design Mode
  + CVE-2021-23998 Secure Lock icon could have been spoofed
  + CVE-2021-23961 More internal network hosts could have been probed by a malicious webpage
  + CVE-2021-23999 Blob URLs may have been granted additional privileges
  + CVE-2021-24002 Arbitrary FTP command execution on FTP servers using an encoded URL
  + CVE-2021-29945 Incorrect size computation in WebAssembly JIT could lead to null-reads
  + CVE-2021-29946 Port blocking could be bypassed
  + CVE-2021-29948 Race condition when reading from disk while verifying signatures
  + CVE-2021-23991 An attacker may use Thunderbird's OpenPGP key refresh mechanism to poison an existing key
  + CVE-2021-23992 A crafted OpenPGP key with an invalid user ID could be used to confuse the user
  + CVE-2021-23993 Inability to send encrypted OpenPGP email after importing a crafted OpenPGP key
  + CVE-2021-29949 Thunderbird might execute an alternative OTR library
  + CVE-2021-23981 Texture upload into an unbound backing buffer resulted in an out-of-bound read
  + CVE-2021-23982 Internal network hosts could have been probed by a malicious webpage
  + CVE-2021-23984 Malicious extensions could have spoofed popup information
  + CVE-2021-23987 Memory safety bugs fixed in Thunderbird 78.9

* Wed Mar 10 2021 Andrey Cherepanov <cas@altlinux.org> 78.8.1-alt1
- New version (78.8.1).
- Security fixes:
  + CVE-2021-29950 Logic issue potentially leaves key material unlocked

* Thu Feb 25 2021 Andrey Cherepanov <cas@altlinux.org> 78.8.0-alt1
- New version (78.8.0).
- Security fixes:
  + CVE-2021-23969 Content Security Policy violation report could have contained the destination of a redirect
  + CVE-2021-23968 Content Security Policy violation report could have contained the destination of a redirect
  + CVE-2021-23973 MediaError message property could have leaked information about cross-origin resources
  + CVE-2021-23978 Memory safety bugs fixed in Thunderbird 78.8

* Sat Feb 06 2021 Andrey Cherepanov <cas@altlinux.org> 78.7.1-alt1
- New version (78.7.1).

* Wed Jan 27 2021 Andrey Cherepanov <cas@altlinux.org> 78.7.0-alt1
- New version (78.7.0).
- Security fixes:
  + CVE-2021-23953 Cross-origin information leakage via redirected PDF requests
  + CVE-2021-23954 Type confusion when using logical assignment operators in JavaScript switch statements
  + CVE-2020-15685 IMAP Response Injection when using STARTTLS
  + CVE-2020-26976 HTTPS pages could have been intercepted by a registered service worker when they should not have been
  + CVE-2021-23960 Use-after-poison for incorrectly redeclared JavaScript variables during GC
  + CVE-2021-23964 Memory safety bugs fixed in Thunderbird 78.7

* Tue Jan 12 2021 Andrey Cherepanov <cas@altlinux.org> 78.6.1-alt1
- New version (78.6.1).
- Security fixes:
  + CVE-2020-16044 Use-after-free write when handling a malicious COOKIE-ECHO SCTP chunk

* Tue Dec 15 2020 Andrey Cherepanov <cas@altlinux.org> 78.6.0-alt1
- New version (78.6.0).
- Security fixes:
  + CVE-2020-16042 Operations on a BigInt could have caused uninitialized memory to be exposed
  + CVE-2020-26971 Heap buffer overflow in WebGL
  + CVE-2020-26973 CSS Sanitizer performed incorrect sanitization
  + CVE-2020-26974 Incorrect cast of StyleGenericFlexBasis resulted in a heap use-after-free
  + CVE-2020-26978 Internal network hosts could have been probed by a malicious webpage
  + CVE-2020-35111 The proxy.onRequest API did not catch view-source URLs
  + CVE-2020-35112 Opening an extension-less download may have inadvertently launched an executable instead
  + CVE-2020-35113 Memory safety bugs fixed in Thunderbird 78.6

* Wed Dec 02 2020 Andrey Cherepanov <cas@altlinux.org> 78.5.1-alt1
- New version (78.5.1).
- Security fixes:
  + CVE-2020-26970 Stack overflow due to incorrect parsing of SMTP server response codes

* Thu Nov 19 2020 Andrey Cherepanov <cas@altlinux.org> 78.5.0-alt1
- New version (78.5.0).
- Fixes:
  + CVE-2020-26951 Parsing mismatches could confuse and bypass security sanitizer for chrome privileged code
  + CVE-2020-16012 Variable time processing of cross-origin images during drawImage calls
  + CVE-2020-26953 Fullscreen could be enabled without displaying the security UI
  + CVE-2020-26956 XSS through paste (manual and clipboard API)
  + CVE-2020-26958 Requests intercepted through ServiceWorkers lacked MIME type restrictions
  + CVE-2020-26959 Use-after-free in WebRequestService
  + CVE-2020-26960 Potential use-after-free in uses of nsTArray
  + CVE-2020-15999 Heap buffer overflow in freetype
  + CVE-2020-26961 DoH did not filter IPv4 mapped IP Addresses
  + CVE-2020-26965 Software keyboards may have remembered typed passwords
  + CVE-2020-26966 Single-word search queries were also broadcast to local network
  + CVE-2020-26968 Memory safety bugs fixed in Thunderbird 78.5
- Fix guess timezone for calendar (ALT #38081).

* Thu Nov 12 2020 Andrey Cherepanov <cas@altlinux.org> 78.4.3-alt1
- New version (78.4.3).

* Wed Nov 11 2020 Andrey Cherepanov <cas@altlinux.org> 78.4.2-alt1
- New version (78.4.2).
- Fixes:
  + CVE-2020-26950 Write side effects in MCallGetProperty opcode not accounted for

* Sat Nov 07 2020 Andrey Cherepanov <cas@altlinux.org> 78.4.1-alt1
- New version (78.4.1).
- Thunderbird now provides thunderbird-enigmail itself.

* Thu Oct 22 2020 Andrey Cherepanov <cas@altlinux.org> 78.4.0-alt1
- New version (78.4.0).
- Fixes:
  + CVE-2020-15969 Use-after-free in usersctp
  + CVE-2020-15683 Memory safety bugs fixed in Thunderbird 78.4

* Fri Oct 16 2020 Andrey Cherepanov <cas@altlinux.org> 78.3.3-alt1
- New version (78.3.3).

* Wed Oct 07 2020 Andrey Cherepanov <cas@altlinux.org> 78.3.2-alt1
- New version (78.3.2).

* Sat Sep 26 2020 Andrey Cherepanov <cas@altlinux.org> 78.3.1-alt1
- New version (78.3.1).
- Fix Thunderbird crash after updating to 78.3.0.

* Fri Sep 25 2020 Andrey Cherepanov <cas@altlinux.org> 78.3.0-alt1
- New version (78.3.0).
- Fixes:
  + CVE-2020-15677 Download origin spoofing via redirect
  + CVE-2020-15676 XSS when pasting attacker-controlled data into a contenteditable element
  + CVE-2020-15678 When recursing through layers while scrolling, an iterator may have become invalid, resulting in a potential use-after-free
  + CVE-2020-15673 Memory safety bugs fixed in Thunderbird 78.3

* Sat Sep 19 2020 Andrey Cherepanov <cas@altlinux.org> 78.2.2-alt2
- Fix show folders and messages by patches from Debian (ALT #38964).

* Thu Sep 17 2020 Andrey Cherepanov <cas@altlinux.org> 78.2.2-alt1
- New version (78.2.2).

* Wed Sep 02 2020 Andrey Cherepanov <cas@altlinux.org> 78.2.1-alt1
- New version (78.2.1).
- Fixes:
  + CVE-2020-15663 Downgrade attack on the Mozilla Maintenance Service could have resulted in escalation of privilege
  + CVE-2020-15664 Attacker-induced prompt for extension installation
  + CVE-2020-15670 Memory safety bugs fixed in Thunderbird 78.2
- Build without thunderbird-enigmail because this extension is not compatible
  with Thunderbird 78.x.

* Tue Aug 18 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 78.1.1-alt1
- Updated to upstream version 78.1.1 (thx to cas@ and sbolshakov@).
- Fixes:
  + CVE-2020-15652 Potential leak of redirect targets when loading scripts in a worker
  + CVE-2020-6514 WebRTC data channel leaks internal address to peer
  + CVE-2020-15655 Extension APIs could be used to bypass Same-Origin Policy
  + CVE-2020-15653 Bypassing iframe sandbox when allowing popups
  + CVE-2020-6463 Use-after-free in ANGLE gl::Texture::onUnbindAsSamplerTexture
  + CVE-2020-15656 Type confusion for special arguments in IonMonkey
  + CVE-2020-15658 Overriding file type when saving to disk
  + CVE-2020-15657 DLL hijacking due to incorrect loading path
  + CVE-2020-15654 Custom cursor can overlay user interface
  + CVE-2020-15659 Memory safety bugs fixed in Thunderbird 78.1

* Tue Jul 21 2020 Andrey Cherepanov <cas@altlinux.org> 78.0-alt1
- New version (78.0).
- Fixes:
  + CVE-2020-12415 AppCache manifest poisoning due to url encoded character processing
  + CVE-2020-12416 Use-after-free in WebRTC VideoBroadcaster
  + CVE-2020-12417 Memory corruption due to missing sign-extension for ValueTags on ARM64
  + CVE-2020-12418 Information disclosure due to manipulated URL object
  + CVE-2020-12419 Use-after-free in nsGlobalWindowInner
  + CVE-2020-12420 Use-After-Free when trying to connect to a STUN server
  + CVE-2020-15648 X-Frame-Options bypass using object or embed tags
  + CVE-2020-12402 RSA Key Generation vulnerable to side-channel attack
  + CVE-2020-12421 Add-On updates did not respect the same certificate trust rules as software updates
  + CVE-2020-12422 Integer overflow in nsJPEGEncoder::emptyOutputBuffer
  + CVE-2020-12423 DLL Hijacking due to searching %%PATH% for a library
  + CVE-2020-12424 WebRTC permission prompt could have been bypassed by a compromised content process
  + CVE-2020-12425 Out of bound read in Date.parse()
  + CVE-2020-12426 Memory safety bugs fixed in Thunderbird 78
- Build with bundled languages: kk, ru, uk.

* Mon Jul 13 2020 Andrey Cherepanov <cas@altlinux.org> 68.10.0-alt1
- New version (68.10.0).
- Fixes:
  + CVE-2020-12417 Memory corruption due to missing sign-extension for ValueTags on ARM64
  + CVE-2020-12418 Information disclosure due to manipulated URL object
  + CVE-2020-12419 Use-after-free in nsGlobalWindowInner
  + CVE-2020-12420 Use-After-Free when trying to connect to a STUN server
  + CVE-2020-12421 Add-On updates did not respect the same certificate trust rules as software updates
  + MFSA-2020-0001 Automatic account setup leaks Microsoft Exchange login credentials
- Enigmail 2.1.7.

* Thu Jun 04 2020 Andrey Cherepanov <cas@altlinux.org> 68.9.0-alt1
- New version (68.9.0).
- Fixes:
  + CVE-2020-12399 Timing attack on DSA signatures in NSS library
  + CVE-2020-12405 Use-after-free in SharedWorkerService
  + CVE-2020-12406 JavaScript Type confusion with NativeTypes
  + CVE-2020-12410 Memory safety bugs fixed in Thunderbird 68.9.0
  + CVE-2020-12398 Security downgrade with IMAP STARTTLS leads to information leakage

* Fri May 29 2020 Andrey Cherepanov <cas@altlinux.org> 68.8.1-alt2
- Build with default llvm-devel in repository.
- Fix rpm macros placement.

* Sat May 23 2020 Andrey Cherepanov <cas@altlinux.org> 68.8.1-alt1
- New version (68.8.1).
- Fixes:
  + IMAP stability improvements
  + HTML tags in IRC topic changes were rendered incorrectly
  + MailExtensions: Websockets could not be used

* Wed May 06 2020 Andrey Cherepanov <cas@altlinux.org> 68.8.0-alt2
- Add security fixes information to changelog.

* Tue May 05 2020 Andrey Cherepanov <cas@altlinux.org> 68.8.0-alt1
- New version (68.8.0).
- Fixes:
  + CVE-2020-12397 Sender Email Address Spoofing using encoded Unicode characters
  + CVE-2020-12387 Use-after-free during worker shutdown
  + CVE-2020-6831 Buffer overflow in SCTP chunk input validation
  + CVE-2020-12392 Arbitrary local file access with 'Copy as cURL'
  + CVE-2020-12393 Devtools' 'Copy as cURL' feature did not fully escape website-controlled data, potentially leading to command injection
  + CVE-2020-12395 Memory safety bugs fixed in Thunderbird 68.8.0

* Mon May 04 2020 Andrey Cherepanov <cas@altlinux.org> 68.7.0-alt3
- Add Wayland support (ALT #38433).

* Sun Apr 12 2020 Andrey Cherepanov <cas@altlinux.org> 68.7.0-alt2
- Add security fixes information to changelog.

* Wed Apr 08 2020 Andrey Cherepanov <cas@altlinux.org> 68.7.0-alt1
- New version (68.7.0).
- Fixes:
  + CVE-2020-6819 Use-after-free while running the nsDocShell destructor
  + CVE-2020-6820 Use-after-free when handling a ReadableStream
  + CVE-2020-6821 Uninitialized memory could be read when using the WebGL copyTexSubImage method
  + CVE-2020-6822 Out of bounds write in GMPDecodeData when processing large images
  + CVE-2020-6825 Memory safety bugs fixed in Thunderbird 68.7.0
- Enigmail 2.1.6.

* Sat Mar 14 2020 Andrey Cherepanov <cas@altlinux.org> 68.6.0-alt1
- New version (68.6.0).
- Fixed:
  + CVE-2020-6805 Use-after-free when removing data about origins
  + CVE-2020-6806 BodyStream::OnInputStreamReady was missing protections against state confusion
  + CVE-2020-6807 Use-after-free in cubeb during stream destruction
  + CVE-2020-6811 Devtools' 'Copy as cURL' feature did not fully escape website-controlled data, potentially leading to command injection
  + CVE-2019-20503 Out of bounds reads in sctp_load_addresses_from_init
  + CVE-2020-6812 The names of AirPods with personally identifiable information were exposed to websites with camera or microphone permission
  + CVE-2020-6814 Memory safety bugs fixed in Thunderbird 68.6

* Wed Feb 12 2020 Andrey Cherepanov <cas@altlinux.org> 68.5.0-alt1
- New version (68.5.0).
- Fixed:
  + CVE-2020-6793 Out-of-bounds read when processing certain email messages
  + CVE-2020-6794 Setting a master password post-Thunderbird 52 does not delete unencrypted previously stored passwords
  + CVE-2020-6795 Crash processing S/MIME messages with multiple signatures
  + CVE-2020-6797 Extensions granted downloads.open permission could open arbitrary applications on Mac OSX
  + CVE-2020-6798 Incorrect parsing of template tag could result in JavaScript injection
  + CVE-2020-6792 Message ID calculcation was based on uninitialized data
  + CVE-2020-6800 Memory safety bugs fixed in Thunderbird 68.5

* Mon Feb 03 2020 Andrey Cherepanov <cas@altlinux.org> 68.4.2-alt1
- New version.

* Sat Jan 11 2020 Andrey Cherepanov <cas@altlinux.org> 68.4.1-alt1
- New version (68.4.1).
- Fixed:
  + CVE-2019-17026 IonMonkey type confusion with StoreElementHole and FallibleStoreElement
  + CVE-2019-17015 Memory corruption in parent process during new content process initialization on Windows
  + CVE-2019-17016 Bypass of @namespace CSS sanitization during pasting
  + CVE-2019-17017 Type Confusion in XPCVariant.cpp
  + CVE-2019-17021 Heap address disclosure in parent process during content process initialization on Windows
  + CVE-2019-17022 CSS sanitization does not escape HTML tags
  + CVE-2019-17024 Memory safety bugs fixed in Thunderbird 68.4.1
- Enigmail 2.1.5.

* Mon Dec 23 2019 Andrey Cherepanov <cas@altlinux.org> 68.3.1-alt1
- New version (68.3.1).
- Fixed:
  + CVE-2019-17008 Use-after-free in worker destruction
  + CVE-2019-13722 Stack corruption due to incorrect number of arguments in WebRTC code
  + CVE-2019-11745 Out of bounds write in NSS when encrypting with a block cipher
  + CVE-2019-17009 Updater temporary files accessible to unprivileged processes
  + CVE-2019-17010 Use-after-free when performing device orientation checks
  + CVE-2019-17005 Buffer overflow in plain text serializer
  + CVE-2019-17011 Use-after-free when retrieving a document in antitracking
  + CVE-2019-17012 Memory safety bugs fixed in Firefox 71, Firefox ESR 68.3, and Thunderbird 68.3
- Enigmail 2.1.4.

* Sat Nov 09 2019 Andrey Cherepanov <cas@altlinux.org> 68.2.2-alt1
- New version (68.2.2).
- Fixed:
  + CVE-2019-15903 Heap overflow in expat library in XML_GetCurrentLineNumber
  + CVE-2019-11757 Use-after-free when creating index updates in IndexedDB
  + CVE-2019-11758 Potentially exploitable crash due to 360 Total Security
  + CVE-2019-11759 Stack buffer overflow in HKDF output
  + CVE-2019-11760 Stack buffer overflow in WebRTC networking
  + CVE-2019-11761 Unintended access to a privileged JSONView object
  + CVE-2019-11762 document.domain-based origin isolation has same-origin-property violation
  + CVE-2019-11763 Incorrect HTML parsing results in XSS bypass technique
  + CVE-2019-11764 Memory safety bugs fixed in Thunderbird 68.2
- Enigmail 2.1.3.

* Sun Oct 13 2019 Andrey Cherepanov <cas@altlinux.org> 68.1.2-alt1
- New version (68.1.2).
- Fixed:
  + CVE-2019-11739 Covert Content Attack on S/MIME encryption using a crafted multipart/alternative message
  + CVE-2019-11746 Use-after-free while manipulating video
  + CVE-2019-11744 XSS by breaking out of title and textarea elements using innerHTML
  + CVE-2019-11742 Same-origin policy violation with SVG filters and canvas to steal cross-origin images
  + CVE-2019-11752 Use-after-free while extracting a key value in IndexedDB
  + CVE-2019-11743 Cross-origin access to unload event attributes
  + CVE-2019-11740 Memory safety bugs fixed in Firefox 69, Firefox ESR 68.1, Firefox ESR 60.9, Thunderbird 68.1, and Thunderbird 60.9
  + CVE-2019-11755 Spoofing a message author via a crafted S/MIME message

* Thu Aug 29 2019 Andrey Cherepanov <cas@altlinux.org> 68.0-alt1
- New version (68.0).
- Fixed:
  + CVE-2019-9811 Sandbox escape via installation of malicious language pack
  + CVE-2019-11711 Script injection within domain through inner window reuse
  + CVE-2019-11712 Cross-origin POST requests can be made with NPAPI plugins by following 308 redirects
  + CVE-2019-11713 Use-after-free with HTTP/2 cached stream
  + CVE-2019-11729 Empty or malformed p256-ECDH public keys may trigger a segmentation fault
  + CVE-2019-11715 HTML parsing error can contribute to content XSS
  + CVE-2019-11717 Caret character improperly escaped in origins
  + CVE-2019-11719 Out-of-bounds read when importing curve25519 private key
  + CVE-2019-11730 Same-origin policy treats all files in a directory as having the same-origin
  + CVE-2019-11709 Memory safety bugs fixed in Firefox 68, Firefox ESR 60.8, and Thunderbird 60.8
- Enigmail 2.1.2.

* Wed Jul 10 2019 Andrey Cherepanov <cas@altlinux.org> 60.8.0-alt1
- New version (60.8.0).
- Fixed:
  + CVE-2019-9811 Sandbox escape via installation of malicious language pack
  + CVE-2019-11711 Script injection within domain through inner window reuse
  + CVE-2019-11712 Cross-origin POST requests can be made with NPAPI plugins by following 308 redirects
  + CVE-2019-11713 Use-after-free with HTTP/2 cached stream
  + CVE-2019-11729 Empty or malformed p256-ECDH public keys may trigger a segmentation fault
  + CVE-2019-11715 HTML parsing error can contribute to content XSS
  + CVE-2019-11717 Caret character improperly escaped in origins
  + CVE-2019-11719 Out-of-bounds read when importing curve25519 private key
  + CVE-2019-11730 Same-origin policy treats all files in a directory as having the same-origin
  + CVE-2019-11709 Memory safety bugs fixed in Firefox 68, Firefox ESR 60.8, and Thunderbird 60.8
- Enigmail 2.0.12.

* Wed Jul 03 2019 Gleb F-Malinovskiy <glebfm@altlinux.org> 60.7.2-alt2
- Added ppc64le support.

* Sat Jun 22 2019 Andrey Cherepanov <cas@altlinux.org> 60.7.2-alt1
- New version (60.7.2).
- Fixed:
  + CVE-2019-11707 Type confusion in Array.pop
  + CVE-2019-11708 sandbox escape using Prompt:Open

* Tue Jun 18 2019 Andrey Cherepanov <cas@altlinux.org> 60.7.1-alt2
- enigmail: disable pEpAutoDownload.

* Fri Jun 14 2019 Andrey Cherepanov <cas@altlinux.org> 60.7.1-alt1
- New version (60.7.1).
- Fixed:
  + CVE-2019-11703 Heap buffer overflow in icalparser.c
  + CVE-2019-11704 Heap buffer overflow in icalvalue.c
  + CVE-2019-11705 Stack buffer overflow in icalrecur.c
  + CVE-2019-11706 Type confusion in icalproperty.c
- Enigmail 2.0.11.
- thunderbird-enigmail now requires pinentry-x11 (ALT #18790).
- Use juniorModeForceOff by default in Enigmail (ALT #36447).
- Fix l10n dtd of Enigmail.

* Mon May 20 2019 Andrey Cherepanov <cas@altlinux.org> 60.7.0-alt1
- New version (60.7.0).
- Fixed:
  + CVE-2019-9815 Disable hyperthreading on content JavaScript threads on macOS
  + CVE-2019-9816 Type confusion with object groups and UnboxedObjects
  + CVE-2019-9817 Stealing of cross-domain images using canvas
  + CVE-2019-9818 Use-after-free in crash generation server
  + CVE-2019-9819 Compartment mismatch with fetch API
  + CVE-2019-9820 Use-after-free of ChromeEventHandler by DocShell
  + CVE-2019-11691 Use-after-free in XMLHttpRequest
  + CVE-2019-11692 Use-after-free removing listeners in the event listener manager
  + CVE-2019-11693 Buffer overflow in WebGL bufferdata on Linux
  + CVE-2019-7317 Use-after-free in png_image_free of libpng library
  + CVE-2019-9797 Cross-origin theft of images with createImageBitmap
  + CVE-2018-18511 Cross-origin theft of images with ImageBitmapRenderingContext
  + CVE-2019-11694 Uninitialized memory memory leakage in Windows sandbox
  + CVE-2019-11698 Theft of user history data through drag and drop of hyperlinks to and from bookmarks
  + CVE-2019-5798 Out-of-bounds read in Skia
  + CVE-2019-9800 Memory safety bugs fixed in Firefox 67, Firefox ESR 60.7, and Thunderbird 60.7

* Mon Apr 22 2019 Andrey Cherepanov <cas@altlinux.org> 60.6.1-alt2
- Fix global serch indexing by link with bundled sqlite3 (ALT #35761).

* Tue Mar 26 2019 Andrey Cherepanov <cas@altlinux.org> 60.6.1-alt1
- New version (60.6.1).
- Fixes:
  + CVE-2019-9810 IonMonkey MArraySlice has incorrect alias information
  + CVE-2019-9813 Ionmonkey type confusion with __proto__ mutations

* Thu Mar 21 2019 Andrey Cherepanov <cas@altlinux.org> 60.6.0-alt1
- New version (60.6.0).
- Fixes:
  + CVE-2019-9790 Use-after-free when removing in-use DOM elements
  + CVE-2019-9791 Type inference is incorrect for constructors entered through on-stack replacement with IonMonkey
  + CVE-2019-9792 IonMonkey leaks JS_OPTIMIZED_OUT magic value to script
  + CVE-2019-9793 Improper bounds checks when Spectre mitigations are disabled
  + CVE-2019-9794 Command line arguments not discarded during execution
  + CVE-2019-9795 Type-confusion in IonMonkey JIT compiler
  + CVE-2019-9796 Use-after-free with SMIL animation controller
  + CVE-2019-9801 Windows programs that are not 'URL Handlers' are exposed to web content
  + CVE-2018-18506 Proxy Auto-Configuration file can define localhost access to be proxied
  + CVE-2019-9788 Memory safety bugs fixed in Firefox 66, Firefox ESR 60.6, and Thunderbird 60.6
- Build with Clang.

* Wed Feb 27 2019 Andrey Cherepanov <cas@altlinux.org> 60.5.2-alt1
- New version (60.5.2).

* Fri Feb 15 2019 Andrey Cherepanov <cas@altlinux.org> 60.5.1-alt1
- New version (60.5.1).
- Fixes:
  + CVE-2018-18356 Use-after-free in Skia
  + CVE-2019-5785 Integer overflow in Skia
  + CVE-2018-18335 Buffer overflow in Skia with accelerated Canvas 2D
  + CVE-2018-18509 S/MIME signature spoofing

* Fri Feb 01 2019 Andrey Cherepanov <cas@altlinux.org> 60.5.0-alt1
- New version (60.5.0).
- Fixes:
  + CVE-2018-18500 Use-after-free parsing HTML5 stream
  + CVE-2018-18505 Privilege escalation through IPC channel messages
  + CVE-2016-5824 DoS (use-after-free) via a crafted ics file
  + CVE-2018-18501 Memory safety bugs fixed in Firefox 65, Firefox ESR 60.5, and Thunderbird 60.5

* Tue Jan 29 2019 Paul Wolneykien <manowar@altlinux.org> 60.4.0-alt3
- Added Enigmail GOST patch.

* Thu Jan 10 2019 Andrey Cherepanov <cas@altlinux.org> 60.4.0-alt2
- Rebuild with llvm7.0.

* Mon Dec 24 2018 Andrey Cherepanov <cas@altlinux.org> 60.4.0-alt1
- New version (60.4.0).
- Enigmail 2.0.9.
- Fixes:
  + CVE-2018-17466 Buffer overflow and out-of-bounds read in ANGLE library with TextureStorage11
  + CVE-2018-18492 Use-after-free with select element
  + CVE-2018-18493 Buffer overflow in accelerated 2D canvas with Skia
  + CVE-2018-18494 Same-origin policy violation using location attribute and performance.getEntries to steal cross-origin URLs
  + CVE-2018-18498 Integer overflow when calculating buffer sizes for images
  + CVE-2018-12405 Memory safety bugs fixed in Firefox 64, Firefox ESR 60.4, and Thunderbird 60.4

* Sun Dec 09 2018 Andrey Cherepanov <cas@altlinux.org> 60.3.3-alt1
- New version (60.3.3).

* Fri Nov 30 2018 Andrey Cherepanov <cas@altlinux.org> 60.3.2-alt1
- New version (60.3.2).

* Thu Nov 22 2018 Andrey Cherepanov <cas@altlinux.org> 60.3.1-alt1
- New version (60.3.1).

* Fri Nov 02 2018 Andrey Cherepanov <cas@altlinux.org> 60.3.0-alt1
- New version (60.3.0).
- Fixes:
  + CVE-2018-12391 HTTP Live Stream audio data is accessible cross-origin
  + CVE-2018-12392 Crash with nested event loops
  + CVE-2018-12393 Integer overflow during Unicode conversion while loading JavaScript
  + CVE-2018-12389 Memory safety bugs fixed in Firefox ESR 60.3 and Thunderbird 60.3
  + CVE-2018-12390 Memory safety bugs fixed in Firefox 63, Firefox ESR 60.3, and Thunderbird 60.3

* Mon Oct 15 2018 Andrey Cherepanov <cas@altlinux.org> 60.2.1-alt1
- New version (60.2.1).
- Fixes:
  + CVE-2018-12377 Use-after-free in refresh driver timers
  + CVE-2018-12378 Use-after-free in IndexedDB
  + CVE-2018-12379 Out-of-bounds write with malicious MAR file
  + CVE-2017-16541 Proxy bypass using automount and autofs
  + CVE-2018-12376 Memory safety bugs fixed in Firefox 62 and Firefox ESR 60.2
  + CVE-2018-12385 Crash in TransportSecurityInfo due to cached data
  + CVE-2018-12383 Setting a master password post-Firefox 58 does not delete unencrypted previously stored passwords

* Mon Aug 13 2018 Andrey Cherepanov <cas@altlinux.org> 60.0-alt1
- New version (60.0).
- Enigmail 2.0.8.
- Fixes:
  + CVE-2018-12359 Buffer overflow using computed size of canvas element
  + CVE-2018-12360 Use-after-free when using focus()
  + CVE-2018-12361 Integer overflow in SwizzleData
  + CVE-2018-12362 Integer overflow in SSSE3 scaler
  + CVE-2018-5156 Media recorder segmentation fault when track type is changed during capture
  + CVE-2018-12363 Use-after-free when appending DOM nodes
  + CVE-2018-12364 CSRF attacks through 307 redirects and NPAPI plugins
  + CVE-2018-12365 Compromised IPC child process can list local filenames
  + CVE-2018-12371 Integer overflow in Skia library during edge builder allocation
  + CVE-2018-12366 Invalid data handling during QCMS transformations
  + CVE-2018-12367 Timing attack mitigation of PerformanceNavigationTiming
  + CVE-2018-12368 No warning when opening executable SettingContent-ms files
  + CVE-2018-5187 Memory safety bugs fixed in Firefox 61, Firefox ESR 60.1, and Thunderbird 60
  + CVE-2018-5188 Memory safety bugs fixed in Firefox 61, Firefox ESR 60.1, Firefox ESR 52.9, and Thunderbird 60

* Wed Jul 11 2018 Andrey Cherepanov <cas@altlinux.org> 52.9.1-alt1
- New version (52.9.1).
- Complete fix of the EFAIL vulnerability.

* Wed Jul 04 2018 Andrey Cherepanov <cas@altlinux.org> 52.9.0-alt1
- New version (52.9.0).
- Enigmail 2.0.7.
- Fixes:
  + CVE-2018-12359 Buffer overflow using computed size of canvas element
  + CVE-2018-12360 Use-after-free when using focus()
  + CVE-2018-12372 S/MIME and PGP decryption oracles can be built with HTML emails
  + CVE-2018-12373 S/MIME plaintext can be leaked through HTML reply/forward
  + CVE-2018-12362 Integer overflow in SSSE3 scaler
  + CVE-2018-12363 Use-after-free when appending DOM nodes
  + CVE-2018-12364 CSRF attacks through 307 redirects and NPAPI plugins
  + CVE-2018-12365 Compromised IPC child process can list local filenames
  + CVE-2018-12366 Invalid data handling during QCMS transformations
  + CVE-2018-12368 No warning when opening executable SettingContent-ms files
  + CVE-2018-12374 Using form to exfiltrate encrypted mail part by pressing enter in form field
  + CVE-2018-5188 Memory safety bugs fixed in Firefox 60, Firefox ESR 60.1, Firefox ESR 52.9, and Thunderbird 52.9

* Sat May 19 2018 Andrey Cherepanov <cas@altlinux.org> 52.8.0-alt1
- New version (52.8.0).
- Enigmail 2.0.4.
- Fixes:
  + CVE-2018-5183 Backport critical security fixes in Skia
  + CVE-2018-5184 Full plaintext recovery in S/MIME via chosen-ciphertext attack
  + CVE-2018-5154 Use-after-free with SVG animations and clip paths
  + CVE-2018-5155 Use-after-free with SVG animations and text paths
  + CVE-2018-5159 Integer overflow and out-of-bounds write in Skia
  + CVE-2018-5161 Hang via malformed headers
  + CVE-2018-5162 Encrypted mail leaks plaintext through src attribute
  + CVE-2018-5170 Filename spoofing for external attachments
  + CVE-2018-5168 Lightweight themes can be installed without user interaction
  + CVE-2018-5178 Buffer overflow during UTF-8 to Unicode string conversion through legacy extension
  + CVE-2018-5185 Leaking plaintext through HTML forms
  + CVE-2018-5150 Memory safety bugs fixed in Firefox 60, Firefox ESR 52.8, and Thunderbird 52.8
- Build in several threads.

* Sat Mar 24 2018 Andrey Cherepanov <cas@altlinux.org> 52.7.0-alt1
- New version (52.7.0)
- Fixes:
  + CVE-2018-5127 Buffer overflow manipulating SVG animatedPathSegList
  + CVE-2018-5129 Out-of-bounds write with malformed IPC messages
  + CVE-2018-5144 Integer overflow during Unicode conversion
  + CVE-2018-5146 Out of bounds memory write in libvorbis
  + CVE-2018-5125 Memory safety bugs fixed in Firefox 59, Firefox ESR 52.7, and Thunderbird 52.7
  + CVE-2018-5145 Memory safety bugs fixed in Firefox ESR 52.7 and Thunderbird 52.7

* Mon Jan 29 2018 Andrey Cherepanov <cas@altlinux.org> 52.6.0-alt1
- New version (52.6.0)
- Fixes:
  + CVE-2018-5095 Integer overflow in Skia library during edge builder allocation
  + CVE-2018-5096 Use-after-free while editing form elements
  + CVE-2018-5097 Use-after-free when source document is manipulated during XSLT
  + CVE-2018-5098 Use-after-free while manipulating form input elements
  + CVE-2018-5099 Use-after-free with widget listener
  + CVE-2018-5102 Use-after-free in HTML media elements
  + CVE-2018-5103 Use-after-free during mouse event handling
  + CVE-2018-5104 Use-after-free during font face manipulation
  + CVE-2018-5117 URL spoofing with right-to-left text aligned left-to-right
  + CVE-2018-5089 Memory safety bugs fixed in Firefox 58, Firefox ESR 52.6, and Thunderbird 52.6

* Mon Dec 25 2017 Andrey Cherepanov <cas@altlinux.org> 52.5.2-alt1
- New version (52.5.2)
- Enigmail 1.9.9
- Fixes:
  + CVE-2017-7846 JavaScript Execution via RSS in mailbox:// origin
  + CVE-2017-7847 Local path string can be leaked from RSS feed
  + CVE-2017-7848 RSS Feed vulnerable to new line Injection
  + CVE-2017-7829 Mailsploit part 1: From address with encoded null character is cut off in message header display

* Fri Nov 24 2017 Andrey Cherepanov <cas@altlinux.org> 52.5.0-alt1
- New version (52.5.0)
- Fixes:
  + CVE-2017-7828 Use-after-free of PressShell while restyling layout
  + CVE-2017-7830 Cross-origin URL information leak through Resource
  + CVE-2017-7826 Memory safety bugs fixed in Firefox 57, Firefox ESR 52.5, and Thunderbird 52.5

* Sat Oct 07 2017 Andrey Cherepanov <cas@altlinux.org> 52.4.0-alt1
- New version (52.4.0)
- Enigmail 1.9.8.3
- Fixes:
  + CVE-2017-7793 Use-after-free with Fetch API
  + CVE-2017-7818 Use-after-free during ARIA array manipulation
  + CVE-2017-7819 Use-after-free while resizing images in design mode
  + CVE-2017-7824 Buffer overflow when drawing and validating elements with ANGLE
  + CVE-2017-7805 Use-after-free in TLS 1.2 generating handshake hashes
  + CVE-2017-7814 Blob and data URLs bypass phishing and malware protection warnings
  + CVE-2017-7825 OS X fonts render some Tibetan and Arabic unicode characters as spaces
  + CVE-2017-7823 CSP sandbox directive did not create a unique origin
  + CVE-2017-7810 Memory safety bugs fixed in Firefox 56, Firefox ESR 52.4, and Thunderbird 52.4

* Sun Aug 20 2017 Andrey Cherepanov <cas@altlinux.org> 52.3.0-alt1
- New version (52.3.0)
- Enigmail 1.9.8.1

* Mon Jun 26 2017 Andrey Cherepanov <cas@altlinux.org> 52.2.1-alt1
- New version (52.2.1)

* Thu Jun 22 2017 Andrey Cherepanov <cas@altlinux.org> 52.2.0-alt1
- New version (52.2.0)
- Security fixes:
  + CVE-2017-5472: Use-after-free using destroyed node when regenerating trees
  + CVE-2017-7749: Use-after-free during docshell reloading
  + CVE-2017-7750: Use-after-free with track elements
  + CVE-2017-7751: Use-after-free with content viewer listeners
  + CVE-2017-7752: Use-after-free with IME input
  + CVE-2017-7754: Out-of-bounds read in WebGL with ImageInfo object
  + CVE-2017-7756: Use-after-free and use-after-scope logging XHR header errors
  + CVE-2017-7757: Use-after-free in IndexedDB
  + CVE-2017-7778: Vulnerabilities in the Graphite 2 library
  + CVE-2017-7758: Out-of-bounds read in Opus encoder
  + CVE-2017-7763: Mac fonts render some unicode characters as spaces
  + CVE-2017-7764: Domain spoofing with combination of Canadian Syllabics and other unicode blocks
  + CVE-2017-7765: Mark of the Web bypass when saving executable files
  + CVE-2017-5470: Memory safety bugs fixed in Firefox 54 and Firefox ESR 52.2, and Thunderbird 52.2

* Tue May 16 2017 Andrey Cherepanov <cas@altlinux.org> 52.1.1-alt1
- New version (52.1.1)
- New Enigmail 1.9.7

* Tue May 02 2017 Andrey Cherepanov <cas@altlinux.org> 52.1.0-alt1
- New version (52.0.1)
- Security fixes:
  + CVE-2017-5429: Memory safety bugs fixed in Firefox 53, Firefox ESR
  + CVE-2017-5430: Memory safety bugs fixed in Firefox 53, Firefox ESR
  + CVE-2017-5432: Use-after-free in text input selection
  + CVE-2017-5433: Use-after-free in SMIL animation functions
  + CVE-2017-5434: Use-after-free during focus handling
  + CVE-2017-5435: Use-after-free during transaction processing in the
  + CVE-2017-5436: Out-of-bounds write with malicious font in Graphite 2
  + CVE-2017-5438: Use-after-free in nsAutoPtr during XSLT processing
  + CVE-2017-5439: Use-after-free in nsTArray Length() during XSLT
  + CVE-2017-5440: Use-after-free in txExecutionState destructor during
  + CVE-2017-5441: Use-after-free with selection during scroll events
  + CVE-2017-5442: Use-after-free during style changes
  + CVE-2017-5443: Out-of-bounds write during BinHex decoding
  + CVE-2017-5444: Buffer overflow while parsing
  + CVE-2017-5445: Uninitialized values used while parsing
  + CVE-2017-5446: Out-of-bounds read when HTTP/2 DATA frames are sent
  + CVE-2017-5447: Out-of-bounds read during glyph processing
  + CVE-2017-5449: Crash during bidirectional unicode manipulation with
  + CVE-2017-5451: Addressbar spoofing with onblur event
  + CVE-2017-5454: Sandbox escape allowing file system read access through
  + CVE-2017-5459: Buffer overflow in WebGL
  + CVE-2017-5460: Use-after-free in frame selection
  + CVE-2017-5461: Out-of-bounds write in Base64 encoding in NSS
  + CVE-2017-5462: DRBG flaw in NSS
  + CVE-2017-5464: Memory corruption with accessibility and DOM
  + CVE-2017-5465: Out-of-bounds read in ConvolvePixel
  + CVE-2017-5466: Origin confusion when reloading isolated data:text/html
  + CVE-2017-5467: Memory corruption when drawing Skia content
  + CVE-2017-5469: Potential Buffer overflow in flex-generated code
  + CVE-2016-10196: Vulnerabilities in Libevent library

* Mon Apr 17 2017 Andrey Cherepanov <cas@altlinux.org> 52.0.1-alt1
- New version (52.0.1)

* Wed Apr 05 2017 Andrey Cherepanov <cas@altlinux.org> 52.0-alt1
- New version (52.0)

* Tue Mar 07 2017 Andrey Cherepanov <cas@altlinux.org> 45.8.0-alt1
- New versoin (45.8.0)

* Fri Mar 03 2017 Andrey Cherepanov <cas@altlinux.org> 45.7.1-alt1
- New version (45.7.1)
- Add windows-1251 to sendDefaultCharsetList
- Fix subdirectory name from mozilla to thunderbird-<version>

* Thu Feb 02 2017 Anton Farygin <rider@altlinux.ru> 45.7.0-alt3
- prevent thunderbird segfault due overoptimisation of new gcc6 (closes: #33048)

* Fri Jan 27 2017 Vladimir Didenko <cow@altlinux.org> 45.7.0-alt2
- Disable null pointer gcc6 optimization (closes: #33048)

* Thu Jan 26 2017 Andrey Cherepanov <cas@altlinux.org> 45.7.0-alt1
- New version (45.7.0)

* Sat Jan 21 2017 Andrey Cherepanov <cas@altlinux.org> 45.6.0-alt2
- Fix build with GCC 6.1

* Thu Dec 29 2016 Andrey Cherepanov <cas@altlinux.org> 45.6.0-alt1
- New version (45.6.0)

* Thu Dec 01 2016 Andrey Cherepanov <cas@altlinux.org> 45.5.1-alt1
- New version (45.5.1)
- Security fixes:
  + MFSA 2016-92 Firefox SVG Animation Remote Code Execution

* Mon Nov 21 2016 Andrey Cherepanov <cas@altlinux.org> 45.5.0-alt1
- New version (45.5.0)
- Enigmail 1.9.6.1

* Sat Oct 01 2016 Andrey Cherepanov <cas@altlinux.org> 45.4.0-alt1
- New version (45.4.0)

* Mon Sep 05 2016 Andrey Cherepanov <cas@altlinux.org> 45.3.0-alt1
- New version (45.3.0)
- Enigmail 1.9.5
- Remove separate package with Lightning because Lightning is part of
  Thunderbird

* Sat Jul 02 2016 Andrey Cherepanov <cas@altlinux.org> 45.2.0-alt1
- New version (45.2.0)
- Enigmail 1.9.3

* Wed Jun 01 2016 Andrey Cherepanov <cas@altlinux.org> 45.1.1-alt1
- New version (45.1.1)

* Fri May 20 2016 Andrey Cherepanov <cas@altlinux.org> 45.1.0-alt1
- New version (45.1.0)
- Enigmail 1.9.2
- Set correct URL and version to extension packages

* Thu Apr 14 2016 Andrey Cherepanov <cas@altlinux.org> 45.0.0-alt1
- New version (45.0.0)

* Mon Mar 28 2016 Andrey Cherepanov <cas@altlinux.org> 38.7.1-alt1
- New version (38.7.1)

* Tue Mar 15 2016 Andrey Cherepanov <cas@altlinux.org> 38.7.0-alt1
- New version (38.7.0)
- Enigmail (1.9.1)
- Obsoletes thunderbird-esr

* Wed Feb 17 2016 Andrey Cherepanov <cas@altlinux.org> 38.6.0-alt1
- New version
- Security fixes:
  + MFSA 2016-14 Vulnerabilities in Graphite 2
  + MFSA 2016-03 Buffer overflow in WebGL after out of memory allocation
  + MFSA 2016-01 Miscellaneous memory safety hazards (rv:44.0 / rv:38.6)
  + MFSA 2015-150 MD5 signatures accepted within TLS 1.2
    ServerKeyExchange in server signature

* Sun Jan 17 2016 Andrey Cherepanov <cas@altlinux.org> 38.5.1-alt1
- New version

* Sat Dec 26 2015 Andrey Cherepanov <cas@altlinux.org> 38.5.0-alt1
- New version
- Security fixes:
  + MFSA 2015-149 Cross-site reading attack through data and view-source URIs
  + MFSA 2015-146 Integer overflow in MP4 playback in 64-bit versions
  + MFSA 2015-145 Underflow through code inspection
  + MFSA 2015-139 Integer overflow allocating extremely large textures

* Thu Nov 26 2015 Alexey Gladkov <legion@altlinux.ru> 38.4.0-alt1
- New version (38.4.0).
- Enigmail (1.8.2).
- Fixed:
  + 2015-90 Vulnerabilities found through code inspection
  + 2015-88 Heap overflow in gdk-pixbuf when scaling bitmap images
  + 2015-85 Out-of-bounds write with Updater and malicious MAR file
  + 2015-84 Arbitrary file overwriting through Mozilla Maintenance Service with hard links
  + 2015-79 Miscellaneous memory safety hazards (rv:40.0 / rv:38.2)
  + 2015-71 NSS incorrectly permits skipping of ServerKeyExchange
  + 2015-70 NSS accepts export-length DHE keys with regular DHE cipher suites
  + 2015-67 Key pinning is ignored when overridable errors are encountered
  + 2015-66 Vulnerabilities found through code inspection
  + 2015-63 Use-after-free in Content Policy due to microtask execution error
  + 2015-59 Miscellaneous memory safety hazards (rv:39.0 / rv:31.8 / rv:38.1)

* Sat Jun 20 2015 Alexey Gladkov <legion@altlinux.ru> 38.0.1-alt1
- New version (38.0.1).

* Thu Dec 11 2014 Alexey Gladkov <legion@altlinux.ru> 31.3.0-alt1
- New version (31.3.0).
- Fixed:
  + MFSA 2014-90 Apple CoreGraphics framework on OS X 10.10 logging input data to /tmp directory
  + MFSA 2014-89 Bad casting from the BasicThebesLayer to BasicContainerLayer
  + MFSA 2014-88 Buffer overflow while parsing media content
  + MFSA 2014-87 Use-after-free during HTML5 parsing
  + MFSA 2014-85 XMLHttpRequest crashes with some input streams
  + MFSA 2014-83 Miscellaneous memory safety hazards (rv:34.0 / rv:31.3)

* Thu Oct 23 2014 Alexey Gladkov <legion@altlinux.ru> 31.2.0-alt1
- New version (31.2.0).
- Fixed:
  + MFSA 2014-81 Inconsistent video sharing within iframe
  + MFSA 2014-79 Use-after-free interacting with text directionality
  + MFSA 2014-77 Out-of-bounds write with WebM video
  + MFSA 2014-76 Web Audio memory corruption issues with custom waveforms
  + MFSA 2014-75 Buffer overflow during CSS manipulation
  + MFSA 2014-74 Miscellaneous memory safety hazards (rv:33.0 / rv:31.2)

* Thu Sep 25 2014 Alexey Gladkov <legion@altlinux.ru> 31.1.2-alt1
- New version (31.1.2).
- Fixed:
  + MFSA 2014-73 RSA Signature Forgery in NSS
  + MFSA 2014-72 Use-after-free setting text directionality
  + MFSA 2014-70 Out-of-bounds read in Web Audio audio timeline
  + MFSA 2014-69 Uninitialized memory use during GIF rendering
  + MFSA 2014-68 Use-after-free during DOM interactions with SVG
  + MFSA 2014-67 Miscellaneous memory safety hazards (rv:32.0 / rv:31.1 / rv:24.8)

* Mon Jul 28 2014 Alexey Gladkov <legion@altlinux.ru> 31.0-alt1
- New version (31.0).
- Fixed:
  + MFSA 2014-66 IFRAME sandbox same-origin access through redirect
  + MFSA 2014-65 Certificate parsing broken by non-standard character encoding
  + MFSA 2014-64 Crash in Skia library when scaling high quality images
  + MFSA 2014-63 Use-after-free while when manipulating certificates in the trusted cache
  + MFSA 2014-62 Exploitable WebGL crash with Cesium JavaScript library
  + MFSA 2014-61 Use-after-free with FireOnStateChange event
  + MFSA 2014-59 Use-after-free in DirectWrite font handling
  + MFSA 2014-58 Use-after-free in Web Audio due to incorrect control message ordering
  + MFSA 2014-57 Buffer overflow during Web Audio buffering for playback
  + MFSA 2014-56 Miscellaneous memory safety hazards (rv:31.0 / rv:24.7)

* Mon Jul 21 2014 Alexey Gladkov <legion@altlinux.ru> 24.6.0-alt1
- New version (24.6.0).
- Fixed:
  + MFSA 2014-52 Use-after-free with SMIL Animation Controller
  + MFSA 2014-49 Use-after-free and out of bounds issues found using Address Sanitizer
  + MFSA 2014-48 Miscellaneous memory safety hazards (rv:30.0 / rv:24.6)

* Sun May 11 2014 Alexey Gladkov <legion@altlinux.ru> 24.5.0-alt1
- New version (24.5.0).
- Fixed:
  + MFSA 2014-46 Use-after-free in nsHostResolve
  + MFSA 2014-44 Use-after-free in imgLoader while resizing images
  + MFSA 2014-43 Cross-site scripting (XSS) using history navigations
  + MFSA 2014-42 Privilege escalation through Web Notification API
  + MFSA 2014-38 Buffer overflow when using non-XBL object as XBL
  + MFSA 2014-37 Out of bounds read while decoding JPG images
  + MFSA 2014-35 Privilege escalation through Mozilla Maintenance Service Installer
  + MFSA 2014-34 Miscellaneous memory safety hazards (rv:29.0 / rv:24.5)

* Sun Mar 23 2014 Alexey Gladkov <legion@altlinux.ru> 24.4.0-alt1
- New version (24.4.0).
- Fixed:
  + MFSA 2014-32 Out-of-bounds write through TypedArrayObject after neutering
  + MFSA 2014-31 Out-of-bounds read/write through neutering ArrayBuffer objects
  + MFSA 2014-30 Use-after-free in TypeObject
  + MFSA 2014-29 Privilege escalation using WebIDL-implemented APIs
  + MFSA 2014-28 SVG filters information disclosure through feDisplacementMap
  + MFSA 2014-27 Memory corruption in Cairo during PDF font rendering
  + MFSA 2014-26 Information disclosure through polygon rendering in MathML
  + MFSA 2014-17 Out of bounds read during WAV file decoding
  + MFSA 2014-16 Files extracted during updates are not always read only
  + MFSA 2014-15 Miscellaneous memory safety hazards (rv:28.0 / rv:24.4)

* Sun Feb 09 2014 Alexey Gladkov <legion@altlinux.ru> 24.3.0-alt1
- New version (24.3.0).
- Fixed:
  + MFSA 2014-13 Inconsistent JavaScript handling of access to Window objects
  + MFSA 2014-12 NSS ticket handling issues
  + MFSA 2014-09 Cross-origin information leak through web workers
  + MFSA 2014-08 Use-after-free with imgRequestProxy and image proccessing
  + MFSA 2014-04 Incorrect use of discarded images by RasterImage
  + MFSA 2014-02 Clone protected content with XBL scopes
  + MFSA 2014-01 Miscellaneous memory safety hazards (rv:27.0 / rv:24.3)

* Tue Dec 24 2013 Alexey Gladkov <legion@altlinux.ru> 24.2.0-alt1
- New version (24.2.0).
- Fixed:
  + MFSA 2013-117 Mis-issued ANSSI/DCSSI certificate
  + MFSA 2013-116 JPEG information leak
  + MFSA 2013-115 GetElementIC typed array stubs can be generated outside observed typesets
  + MFSA 2013-114 Use-after-free in synthetic mouse movement
  + MFSA 2013-113 Trust settings for built-in roots ignored during EV certificate validation
  + MFSA 2013-111 Segmentation violation when replacing ordered list elements
  + MFSA 2013-109 Use-after-free during Table Editing
  + MFSA 2013-108 Use-after-free in event listeners
  + MFSA 2013-104 Miscellaneous memory safety hazards (rv:26.0 / rv:24.2)

* Thu Nov 21 2013 Alexey Gladkov <legion@altlinux.ru> 24.1.1-alt1
- New version (24.1.1).
- Fixed:
  + MFSA 2013-103 Miscellaneous Network Security Services (NSS) vulnerabilities

* Sun Nov 03 2013 Alexey Gladkov <legion@altlinux.ru> 24.1.0-alt1
- New version (24.1.0).
- Fixed:
  + MFSA 2013-102 Use-after-free in HTML document templates
  + MFSA 2013-101 Memory corruption in workers
  + MFSA 2013-100 Miscellaneous use-after-free issues found through ASAN fuzzing
  + MFSA 2013-98 Use-after-free when updating offline cache
  + MFSA 2013-97 Writing to cycle collected object during image decoding
  + MFSA 2013-96 Improperly initialized memory and overflows in some JavaScript functions
  + MFSA 2013-95 Access violation with XSLT and uninitialized data
  + MFSA 2013-94 Spoofing addressbar though SELECT element
  + MFSA 2013-93 Miscellaneous memory safety hazards (rv:25.0 / rv:24.1 / rv:17.0.10)

* Sun Oct 13 2013 Alexey Gladkov <legion@altlinux.ru> 24.0.1-alt1
- New version (24.0.1).
- Use internal mozldap.
- Fixed:
  + MFSA 2013-92 GC hazard with default compartments and frame chain restoration
  + MFSA 2013-91 User-defined properties on DOM proxies get the wrong "this" object
  + MFSA 2013-90 Memory corruption involving scrolling
  + MFSA 2013-89 Buffer overflow with multi-column, lists, and floats
  + MFSA 2013-88 compartment mismatch re-attaching XBL-backed nodes
  + MFSA 2013-85 Uninitialized data in IonMonkey
  + MFSA 2013-83 Mozilla Updater does not lock MAR file after signature verification
  + MFSA 2013-82 Calling scope for new Javascript objects can lead to memory corruption
  + MFSA 2013-81 Use-after-free with select element
  + MFSA 2013-80 NativeKey continues handling key messages after widget is destroyed
  + MFSA 2013-79 Use-after-free in Animation Manager during stylesheet cloning
  + MFSA 2013-77 Improper state in HTML5 Tree Builder with templates
  + MFSA 2013-76 Miscellaneous memory safety hazards (rv:24.0 / rv:17.0.9)

* Tue Aug 13 2013 Alexey Gladkov <legion@altlinux.ru> 17.0.8-alt1
- New version (17.0.8).
- Fixed:
  + MFSA 2013-75 Local Java applets may read contents of local file system
  + MFSA 2013-73 Same-origin bypass with web workers and XMLHttpRequest
  + MFSA 2013-72 Wrong principal used for validating URI for some Javascript components
  + MFSA 2013-71 Further Privilege escalation through Mozilla Updater
  + MFSA 2013-69 CRMF requests allow for code execution and XSS attacks
  + MFSA 2013-68 Document URI misrepresentation and masquerading
  + MFSA 2013-66 Buffer overflow in Mozilla Maintenance Service and Mozilla Updater
  + MFSA 2013-63 Miscellaneous memory safety hazards (rv:23.0 / rv:17.0.8)

* Sun Jun 30 2013 Alexey Gladkov <legion@altlinux.ru> 17.0.7-alt1
- New version (17.0.7).
- Fixed:
  + MFSA 2013-59 XrayWrappers can be bypassed to run user defined methods in a privileged context
  + MFSA 2013-56 PreserveWrapper has inconsistent behavior
  + MFSA 2013-55 SVG filters can lead to information disclosure
  + MFSA 2013-54 Data in the body of XHR HEAD requests leads to CSRF attacks
  + MFSA 2013-53 Execution of unmapped memory through onreadystatechange event
  + MFSA 2013-51 Privileged content access and execution via XBL
  + MFSA 2013-50 Memory corruption found using Address Sanitizer
  + MFSA 2013-49 Miscellaneous memory safety hazards (rv:22.0 / rv:17.0.7)

* Wed Jun 05 2013 Alexey Gladkov <legion@altlinux.ru> 17.0.6-alt1
- New version (17.0.6).
- Fixed:
  + MFSA 2013-48 Memory corruption found using Address Sanitizer
  + MFSA 2013-47 Uninitialized functions in DOMSVGZoomEvent
  + MFSA 2013-46 Use-after-free with video and onresize event
  + MFSA 2013-44 Local privilege escalation through Mozilla Maintenance Service
  + MFSA 2013-42 Privileged access for content level constructor
  + MFSA 2013-41 Miscellaneous memory safety hazards (rv:21.0 / rv:17.0.6)

* Thu Apr 11 2013 Alexey Gladkov <legion@altlinux.ru> 17.0.5-alt1
- New version (17.0.5).
- Enigmail (1.5.1).
- Fixed:
  + MFSA 2013-40 Out-of-bounds array read in CERT_DecodeCertPackage
  + MFSA 2013-38 Cross-site scripting (XSS) using timed history navigations
  + MFSA 2013-36 Bypass of SOW protections allows cloning of protected nodes
  + MFSA 2013-35 WebGL crash with Mesa graphics driver on Linux
  + MFSA 2013-34 Privilege escalation through Mozilla Updater
  + MFSA 2013-32 Privilege escalation through Mozilla Maintenance Service
  + MFSA 2013-31 Out-of-bounds write in Cairo library
  + MFSA 2013-30 Miscellaneous memory safety hazards (rv:20.0 / rv:17.0.5)
  + MFSA 2013-29 Use-after-free in HTML Editor

* Fri Mar 01 2013 Alexey Gladkov <legion@altlinux.ru> 17.0.3-alt1
- New version (17.0.3).
- Fixed:
  + MFSA 2013-28 Use-after-free, out of bounds read, and buffer overflow issues found using Address Sanitizer
  + MFSA 2013-27 Phishing on HTTPS connection through malicious proxy
  + MFSA 2013-26 Use-after-free in nsImageLoadingContent
  + MFSA 2013-25 Privacy leak in JavaScript Workers
  + MFSA 2013-24 Web content bypass of COW and SOW security wrappers
  + MFSA 2013-21 Miscellaneous memory safety hazards (rv:19.0 / rv:17.0.3)

* Thu Jan 17 2013 Alexey Gladkov <legion@altlinux.ru> 17.0.2-alt1
- New version (17.0.2).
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
  + MFSA 2013-05 Use-after-free when displaying table with many columns and column groups
  + MFSA 2013-04 URL spoofing in addressbar during page loads
  + MFSA 2013-03 Buffer Overflow in Canvas
  + MFSA 2013-02 Use-after-free and buffer overflow issues found using Address Sanitizer
  + MFSA 2013-01 Miscellaneous memory safety hazards (rv:18.0/ rv:10.0.12 / rv:17.0.2)

* Fri Nov 23 2012 Alexey Gladkov <legion@altlinux.ru> 17.0-alt1
- New version (17.0).
- Fixed:
  + MFSA 2012-106 Use-after-free, buffer overflow, and memory corruption issues found using Address Sanitizer
  + MFSA 2012-105 Use-after-free and buffer overflow issues found using Address Sanitizer
  + MFSA 2012-103 Frames can shadow top.location
  + MFSA 2012-101 Improper character decoding in HZ-GB-2312 charset
  + MFSA 2012-100 Improper security filtering for cross-origin wrappers
  + MFSA 2012-99 XrayWrappers exposes chrome-only properties when not in chrome compartment
  + MFSA 2012-97 XMLHttpRequest inherits incorrect principal within sandbox
  + MFSA 2012-96 Memory corruption in str_unescape
  + MFSA 2012-94 Crash when combining SVG text on path with CSS
  + MFSA 2012-93 evalInSanbox location context incorrectly applied
  + MFSA 2012-92 Buffer overflow while rendering GIF images
  + MFSA 2012-91 Miscellaneous memory safety hazards (rv:17.0/ rv:10.0.11)

* Thu Nov 01 2012 Alexey Gladkov <legion@altlinux.ru> 16.0.2-alt1
- New version (16.0.2).
- Fixed:
  + MFSA 2012-90 Fixes for Location object issues
  + MFSA 2012-67 Installer will launch incorrect executable following new installation

* Tue Oct 23 2012 Alexey Gladkov <legion@altlinux.ru> 16.0.1-alt1
- New version (16.0.1).
- Enigmail (1.4.5).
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
  + MFSA 2012-77 Some DOMWindowUtils methods bypass security checks
  + MFSA 2012-76 Continued access to initial origin after setting document.domain
  + MFSA 2012-75 select element persistance allows for attacks
  + MFSA 2012-74 Miscellaneous memory safety hazards (rv:16.0/ rv:10.0.8)

* Wed Aug 29 2012 Alexey Gladkov <legion@altlinux.ru> 15.0-alt1
- New version (15.0).
- Fixed:
  + MFSA 2012-72 Web console eval capable of executing chrome-privileged code
  + MFSA 2012-70 Location object security checks bypassed by chrome code
  + MFSA 2012-68 DOMParser loads linked resources in extensions when parsing text/html
  + MFSA 2012-67 Installer will launch incorrect executable following new installation
  + MFSA 2012-65 Out-of-bounds read in format-number in XSLT
  + MFSA 2012-64 Graphite 2 memory corruption
  + MFSA 2012-63 SVG buffer overflow and use-after-free issues
  + MFSA 2012-62 WebGL use-after-free and memory corruption
  + MFSA 2012-61 Memory corruption with bitmap format images with negative height
  + MFSA 2012-59 Location object can be shadowed using Object.defineProperty
  + MFSA 2012-58 Use-after-free issues found using Address Sanitizer
  + MFSA 2012-57 Miscellaneous memory safety hazards (rv:15.0/ rv:10.0.7)

* Mon Jul 30 2012 Alexey Gladkov <legion@altlinux.ru> 14.0-alt1
- New version (14.0).
- Fixed:
  + MFSA 2012-56 Code execution through javascript: URLs
  + MFSA 2012-53 Content Security Policy 1.0 implementation errors cause data leakage
  + MFSA 2012-52 JSDependentString::undepend string conversion results in memory corruption
  + MFSA 2012-51 X-Frame-Options header ignored when duplicated
  + MFSA 2012-50 Out of bounds read in QCMS
  + MFSA 2012-49 Same-compartment Security Wrappers can be bypassed
  + MFSA 2012-48 use-after-free in nsGlobalWindow::PageHidden
  + MFSA 2012-47 Improper filtering of javascript in HTML feed-view
  + MFSA 2012-45 Spoofing issue with location
  + MFSA 2012-44 Gecko memory corruption
  + MFSA 2012-42 Miscellaneous memory safety hazards (rv:14.0/ rv:10.0.6)

* Thu Jul 05 2012 Alexey Gladkov <legion@altlinux.ru> 13.0.1-alt1
- New version (13.0.1).
- Fixed:
  + MFSA 2012-40 Buffer overflow and use-after-free issues found using Address Sanitizer
  + MFSA 2012-39 NSS parsing errors with zero length items
  + MFSA 2012-38 Use-after-free while replacing/inserting a node in a document
  + MFSA 2012-37 Information disclosure though Windows file shares and shortcut files
  + MFSA 2012-36 Content Security Policy inline-script bypass
  + MFSA 2012-35 Privilege escalation through Mozilla Updater and Windows Updater Service
  + MFSA 2012-34 Miscellaneous memory safety hazards

* Wed May 09 2012 Alexey Gladkov <legion@altlinux.ru> 12.0.1-alt1
- New version (12.0.1).
- Use internal libcairo.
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
  + MFSA 2012-20 Miscellaneous memory safety hazards (rv:12.0/ rv:10.0.4)

* Fri Apr 20 2012 Alexey Gladkov <legion@altlinux.ru> 11.0.1-alt1
- New version (11.0.1).
- Fixed:
  + MFSA 2012-19 Miscellaneous memory safety hazards (rv:11.0/ rv:10.0.3 / rv:1.9.2.28)
  + MFSA 2012-18 window.fullScreen writeable by untrusted content
  + MFSA 2012-17 Crash when accessing keyframe cssText after dynamic modification
  + MFSA 2012-16 Escalation of privilege with Javascript: URL as home page
  + MFSA 2012-15 XSS with multiple Content Security Policy headers
  + MFSA 2012-14 SVG issues found with Address Sanitizer
  + MFSA 2012-13 XSS with Drag and Drop and Javascript: URL

* Thu Feb 23 2012 Alexey Gladkov <legion@altlinux.ru> 10.0.2-alt1
- New version (10.0.2).
- Fixed:
  + MFSA 2012-11 libpng integer overflow
  + MFSA 2012-10 use after free in nsXBLDocumentInfo::ReadPrototypeBindings
  + MFSA 2012-08 Crash with malformed embedded XSLT stylesheets
  + MFSA 2012-07 Potential Memory Corruption When Decoding Ogg Vorbis files
  + MFSA 2012-06 Uninitialized memory appended when encoding icon images may cause information disclosure
  + MFSA 2012-05 Frame scripts calling into untrusted objects bypass security checks
  + MFSA 2012-04 Child nodes from nsDOMAttribute still accessible after removal of nodes
  + MFSA 2012-03 <iframe> element exposed across domains via name attribute
  + MFSA 2012-01 Miscellaneous memory safety hazards (rv:10.0/ rv:1.9.2.26)
  + MFSA 2011-58 Crash scaling <video> to extreme sizes
  + MFSA 2011-57 Crash when plugin removes itself on Mac OS X
  + MFSA 2011-56 Key detection without JavaScript via SVG animation
  + MFSA 2011-55 nsSVGValue out-of-bounds access
  + MFSA 2011-54 Potentially exploitable crash in the YARR regular expression library
  + MFSA 2011-53 Miscellaneous memory safety hazards (rv:9.0)

* Tue Jan 31 2012 Alexey Gladkov <legion@altlinux.ru> 8.0-alt2
- Rebuilt with libvpx.

* Tue Nov 15 2011 Alexey Gladkov <legion@altlinux.ru> 8.0-alt1
- New version (8.0).
- Fixed:
  + MFSA 2011-52 Code execution via NoWaiverWrapper
  + MFSA 2011-51 Cross-origin image theft on Mac with integrated Intel GPU
  + MFSA 2011-50 Cross-origin data theft using canvas and Windows D2D
  + MFSA 2011-49 Memory corruption while profiling using Firebug
  + MFSA 2011-48 Miscellaneous memory safety hazards (rv:8.0)
  + MFSA 2011-47 Potential XSS against sites using Shift-JIS
  + MFSA 2011-44 Use after free reading OGG headers
  + MFSA 2011-42 Potentially exploitable crash in the YARR regular expression library
  + MFSA 2011-40 Code installation through holding down Enter
  + MFSA 2011-39 Defense against multiple Location headers due to CRLF Injection
  + MFSA 2011-36 Miscellaneous memory safety hazards (rv:7.0 / rv:1.9.2.23)

* Tue Sep 06 2011 Alexey Gladkov <legion@altlinux.ru> 6.0.1-alt1
- New version (6.0.1).
- Fixed:
  + MFSA 2011-34 Protection against fraudulent DigiNotar certificates

* Thu Aug 25 2011 Alexey Gladkov <legion@altlinux.ru> 6.0-alt1
- New version (6.0).
- Add GIO support (ALT#11503).
- Fixed:
  + MFSA 2011-31 Security issues addressed in Thunderbird 6

* Thu Jul 21 2011 Alexey Gladkov <legion@altlinux.ru> 5.0-alt1
- New version (5.0).
- Remove gnome-support subpackage.

* Sat Apr 09 2011 Alexey Gladkov <legion@altlinux.ru> 3.1.9-alt1.20110409
- New snapshot (3.1.9 20110409).
- Use xdg-open (ALT#25403).

* Tue Mar 08 2011 Alexey Gladkov <legion@altlinux.ru> 3.1.9-alt1.20110308
- New version (3.1.9 20110308).
- Fixed:
  + MFSA 2011-09 Crash caused by corrupted JPEG image
  + MFSA 2011-08 ParanoidFragmentSink allows javascript: URLs in chrome documents
  + MFSA 2011-01 Miscellaneous memory safety hazards (rv:1.9.2.14/ 1.9.1.17)

* Sun Jan 23 2011 Alexey Gladkov <legion@altlinux.ru> 3.1.7-alt1.20110123
- New snapshot (3.1.7 20110123)
- Fix update request (ALT#23867)

* Sun Aug 15 2010 Alexey Gladkov <legion@altlinux.ru> 3.1.2-alt1.20100815
- New snapshot (3.1.2 20100810)
- Fixed:
  + MFSA 2010-47 Cross-origin data leakage from script filename in error messages
  + MFSA 2010-46 Cross-domain data theft using CSS
  + MFSA 2010-44 Characters mapped to U+FFFD in 8 bit encodings cause subsequent character to vanish
  + MFSA 2010-43 Same-origin bypass using canvas context
  + MFSA 2010-42 Cross-origin data disclosure via Web Workers and importScripts
  + MFSA 2010-41 Remote code execution using malformed PNG image
  + MFSA 2010-40 nsTreeSelection dangling pointer remote code execution vulnerability
  + MFSA 2010-39 nsCSSValue::Array index integer overflow
  + MFSA 2010-38 Arbitrary code execution using SJOW and fast native function
  + MFSA 2010-34 Miscellaneous memory safety hazards (rv:1.9.2.7/ 1.9.1.11)

* Tue Jun 29 2010 Alexey Gladkov <legion@altlinux.ru> 3.1.1-alt1.20100626
- New snapshot

* Mon Apr 05 2010 Alexey Gladkov <legion@altlinux.ru> 3.0.4-alt1.20100404
- New snapshot (3.0.4 20100404)
- Add gnome support.
- Fixed:
  + MFSA 2010-24 XMLDocument::load() doesn't check nsIContentPolicy
  + MFSA 2010-22 Update NSS to support TLS renegotiation indication
  + MFSA 2010-18 Dangling pointer vulnerability in nsTreeContentView
  + MFSA 2010-17 Remote code execution with use-after-free in nsTreeSelection
  + MFSA 2010-16 Crashes with evidence of memory corruption (rv:1.9.2.2/ 1.9.1.9/ 1.9.0.19)

* Thu Jan 28 2010 Alexey Gladkov <legion@altlinux.ru> 3.0.1-alt1.20100128
- New snapshot (3.0.1 20100128)

* Thu Nov 26 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20091126
- New snapshot (3.0 20091126)

* Sun Oct 18 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20091018
- New snapshot (3.0 20091018)

* Sun Oct 11 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20091010
- New snapshot (3.0 20091010)

* Tue Sep 29 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090929
- New snapshot (3.0 20090929)

* Tue Sep 01 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090917
- New snapshot (3.0 20090917)

* Mon Aug 17 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090817
- New snapshot (3.0 20090817)

* Wed Jul 29 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090729
- New snapshot (3.0 20090729)

* Mon Jun 01 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090601
- New snapshot (3.0 20090601)

* Sun Apr 26 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090424
- New snapshot (3.0 20090424)

* Thu Mar 12 2009 Alexey Gladkov <legion@altlinux.ru> 3.0-alt1.20090312
- New snapshot (3.0 20090312)
- Use system mozsqlite3 (sqlite3 unsupported)

* Mon Nov 24 2008 Alexey Gladkov <legion@altlinux.ru> 2.0.0.18-alt1
- New version (2.0.0.18)
- Fixed:
    + MFSA 2008-59 Script access to .documentURI and .textContent in mail
    + MFSA 2008-58 Parsing error in E4X default namespace
    + MFSA 2008-56 nsXMLHttpRequest::NotifyEventListeners() same-origin violation
    + MFSA 2008-55 Crash and remote code execution in nsFrameManager
    + MFSA 2008-52 Crashes with evidence of memory corruption (rv:1.9.0.4/1.8.1.18)
    + MFSA 2008-50 Crash and remote code execution via __proto__ tampering
    + MFSA 2008-48 Image stealing via canvas and HTTP redirect

* Tue Nov 18 2008 Alexey Gladkov <legion@altlinux.ru> 2.0.0.17-alt1
- New version (2.0.0.17)
- Fixed:
    + MFSA 2008-46 Heap overflow when canceling newsgroup message
    + MFSA 2008-44 resource: traversal vulnerabilities
    + MFSA 2008-43 BOM characters stripped from JavaScript before execution
    + MFSA 2008-42 Crashes with evidence of memory corruption (rv:1.9.0.2/1.8.1.17)
    + MFSA 2008-41 Privilege escalation via XPCnativeWrapper pollution
    + MFSA 2008-38 nsXMLDocument::OnChannelRedirect() same-origin violation
    + MFSA 2008-37 UTF-8 URL stack buffer overflow
    + MFSA 2008-34 Remote code execution by overflowing CSS reference counter
    + MFSA 2008-33 Crash and remote code execution in block reflow
    + MFSA 2008-31 Peer-trusted certs can use alt names to spoof
    + MFSA 2008-29 Faulty .properties file results in uninitialized memory being used
    + MFSA 2008-26 Buffer length checks in MIME processing
    + MFSA 2008-25 Arbitrary code execution in mozIJSSubScriptLoader.loadSubScript()
    + MFSA 2008-24 Chrome script loading from fastload file
    + MFSA 2008-21 Crashes with evidence of memory corruption (rv:1.8.1.15)

* Thu Jul 17 2008 Alexey Gladkov <legion@altlinux.ru> 2.0.0.14-alt2
- Bugfix build.
- Dont use LD_LIBRARY_PATH in startup scripts.

* Sun May 11 2008 Alexey Gladkov <legion@altlinux.ru> 2.0.0.14-alt1
- New version (2.0.0.14)
- Fixed:
    + MFSA 2008-15 Crashes with evidence of memory corruption (rv:1.8.1.13)
    + MFSA 2008-14 JavaScript privilege escalation and arbitrary code execution

* Sun Mar 02 2008 Alexey Gladkov <legion@altlinux.ru> 2.0.0.12-alt1
- New version (2.0.0.12)
- Fixed:
    + MFSA 2008-12 Heap buffer overflow in external MIME bodies
    + MFSA 2008-05 Directory traversal via chrome: URI
    + MFSA 2008-03 Privilege escalation, XSS, Remote Code Execution
    + MFSA 2008-01 Crashes with evidence of memory corruption (rv:1.8.1.12)
    + MFSA 2007-36 URIs with invalid %-encoding mishandled by Windows
    + MFSA 2007-29 Crashes with evidence of memory corruption (rv:1.8.1.8)
    + MFSA 2007-27 Unescaped URIs passed to external programs
    + MFSA 2007-26 Privilege escalation through chrome-loaded about:blank windows

* Thu Aug 02 2007 Alexey Gladkov <legion@altlinux.ru> 2.0.0.6-alt1
- New version (2.0.0.6)
- Fixed:
    + MFSA 2007-27 Unescaped URIs passed to external programs
    + MFSA 2007-26 Privilege escalation through chrome-loaded about:blank windows

* Fri Jul 20 2007 Alexey Gladkov <legion@altlinux.ru> 2.0.0.5-alt1
- New version (2.0.0.5)
- Fixed:
    + MFSA 2007-23 Remote code execution by launching Firefox from Internet Explorer
    + MFSA 2007-18 Crashes with evidence of memory corruption

* Fri Jun 29 2007 Alexey Gladkov <legion@altlinux.ru> 2.0.0.4-alt1
- New version (2.0.0.4)
- Fix normal icons.
- Fixed:
    + MFSA 2007-15 Security Vulnerability in APOP Authentication
    + MFSA 2007-12 Crashes with evidence of memory corruption (rv:1.8.0.12/1.8.1.4)

* Sun Apr 22 2007 Alexey Gladkov <legion@altlinux.ru> 2.0.0.0-alt1
- New version (2.0.0.0)
- Many bugfixes (see http://weblogs.mozillazine.org/rumblingedge/archives/2007/03/tb_2.html).
- Add RSS files (again).

* Tue Feb 27 2007 Alexey Gladkov <legion@altlinux.ru> 2.0-alt1.b2
- New version (2.0 Beta 2)

* Thu Nov 23 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.8-alt1
- New version (1.5.0.8)
- Remove version specific paths.
- Add %%pre script.
- Improvements to product stability.
- Fixed:
    + MFSA 2006-67 Running Script can be recompiled
    + MFSA 2006-66 RSA signature forgery (variant)
    + MFSA 2006-65 Crashes with evidence of memory corruption (rv:1.8.0.8)
    + MFSA 2006-64 Crashes with evidence of memory corruption (rv:1.8.0.7)
    + MFSA 2006-63 JavaScript execution in mail via XBL
    + MFSA 2006-60 RSA Signature Forgery
    + MFSA 2006-59 Concurrency-related vulnerability
    + MFSA 2006-58 Auto-Update compromise through DNS and SSL spoofing
    + MFSA 2006-57 JavaScript Regular Expression Heap Corruption

* Thu Aug 17 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.5-alt1
- New version (1.5.0.5)
- Build with MozLDAP support.
- Improvements to product stability.
- Fixed:
    + MFSA 2006-55 Crashes with evidence of memory corruption (rv:1.8.0.5)
    + MFSA 2006-54 XSS with XPCNativeWrapper(window).Function(...)
    + MFSA 2006-53 UniversalBrowserRead privilege escalation
    + MFSA 2006-52 PAC privilege escalation using Function.prototype.call
    + MFSA 2006-51 Privilege escalation using named-functions and redefined "new Object()"
    + MFSA 2006-50 JavaScript engine vulnerabilities
    + MFSA 2006-49 Heap buffer overwrite on malformed VCard
    + MFSA 2006-48 JavaScript new Function race condition
    + MFSA 2006-47 Native DOM methods can be hijacked across domains
    + MFSA 2006-46 Memory corruption with simultaneous events
    + MFSA 2006-44 Code execution through deleted frame reference

* Tue May 02 2006 Alexey Gladkov <legion@altlinux.ru> 1.5.0.2-alt1
- New bugfix version.
- Improvements to product stability.
- Fixed:
    + MFSA 2006-28 Security check of js_ValueToFunctionObject() can be circumvented;
    + MFSA 2006-27 Table Rebuilding Code Execution Vulnerability;
    + MFSA 2006-26 Mail Multiple Information Disclosure;
    + MFSA 2006-25 Privilege escalation through Print Preview;
    + MFSA 2006-24 Privilege escalation using crypto.generateCRMFRequest;
    + MFSA 2006-22 CSS Letter-Spacing Heap Overflow Vulnerability;
    + MFSA 2006-21 JavaScript execution in mail when forwarding in-line;
    + MFSA 2006-20 Crashes with evidence of memory corruption (rv:1.8.0.2);
    + MFSA 2006-08 "AnyName" entrainment and access control hazard;
    + MFSA 2006-07 Read beyond buffer while parsing XML;
    + MFSA 2006-06 Integer overflows in E4X, SVG and Canvas;
    + MFSA 2006-05 Localstore.rdf XML injection through XULDocument.persist();
    + MFSA 2006-04 Memory corruption via QueryInterface on Location, Navigator objects;
    + MFSA 2006-02 Changing postion:relative to static corrupts memory;
    + MFSA 2006-01 JavaScript garbage-collection hazards.

* Fri Mar 24 2006 Alexey Gladkov <legion@altlinux.ru> 1.5-alt2
- bugfix build.
- share extension directory fix.

* Tue Feb 21 2006 Alexey Gladkov <legion@altlinux.ru> 1.5-alt1
- new version 1.5
- build with rpm-build-thunderbird (external build macros)
- Build with system NSS and NSPR.
- Buildrequires updated for xorg-7.0 
- directory /usr/share/thunderbird-@version@/extensions was added to extensions search path .
  * this location is controled by the option extensions.dir.extensions .
- Startup script rewritten. Now it is single script.
  * command line shortcut added: altmail:MAILLIST 
    (example: "altmail:devel" -> mailto:devel@list.altlinux.org).
- LDAP support disabled.
- firsttime script removed
- NoX patch removed

* Wed Aug 24 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.6-alt2
- packaging bugfix.
- rpm mascros bugfix.
- The script is added for switching language after installation/removal 
  of a localization package.
- Bug: #6204, #6254 fixed.

* Mon Aug 15 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.6-alt1
- new version.
- firsttime script added.

* Wed May 11 2005 Alexey Gladkov <legion@altlinux.ru> 1.0.2-alt1
- new version;
- RSS missing files add;

* Tue Feb 01 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt4
- update patch thunderbird-1.0-20050201-alt-nox.patch 
  * uninstall-global-theme command-line option was added;
  * update-register command-line option was added;
- thunderbird-1.0-alt-rpm-scripts.tar.bz2 bugfix;

* Thu Jan 27 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt3
- fix crush when comiling with gcc3.4 .

* Wed Jan 19 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt2
- Rebuilt with libstdc++.so.6.

* Thu Jan 06 2005 Alexey Gladkov <legion@altlinux.ru> 1.0-alt1
- new version;
- new extension load scheme;
- uninstall-global-extension option fixed;
- add RPATH=%%_libdir/%%fullname to the all binares;
- rpm macros was updated;
- %%post_ldconfig and %%postun_ldconfig was removed.
- icons updated (thx shrek@);

* Fri Jul 16 2004 Alexey Morozov <morozov@altlinux.org> 0.7.2-alt2
- new version (0.7.2)
- rpm macros file is splitted to base and devel parts
- Russian spec translation
- A patch to handle external URLs w/ url_handler
- Requirements cleanup

* Fri May 07 2004 Alexey Gladkov <legion@altlinux.ru> 0.6-alt1
- New version;
- Splash screen added;
- Default userContent.css added;
- Offline extension added by default;
- Confilct between mozilla-like devel packages was removed.

* Wed Feb 11 2004 Alexey Gladkov <legion@altlinux.ru> 0.5-alt1
- New version.

* Tue Jan 13 2004 Alexey Gladkov <legion@altlinux.ru> 0.4-alt4
- Spec changes.

* Fri Dec 26 2003 Alexey Gladkov <legion@altlinux.ru> 0.4-alt3
- first build for ALT Linux.
- rpm macro added.
- new scheme loading extensions added (thx force@)
- Spec modifications.
