%define ppp_version %(pkg-config --modversion pppd 2>/dev/null || (%{__awk} '/^#define VERSION/ { print $NF }' /usr/include/pppd/patchlevel.h 2>/dev/null||echo none)|/usr/bin/tr -d '"')

Name: sstp-client
Version: 1.0.21
Release: alt1
Summary: Secure Socket Tunneling Protocol (SSTP) Client
Group: System/Servers
License: GPL-2.0-or-later

Url: http://sstp-client.sourceforge.net/
Vcs: https://gitlab.com/sstp-project/sstp-client.git
Source: %name-%version.tar
Source2: %name.tmpfiles

Requires: ppp = %ppp_version
Requires: libsstp = %version-%release
BuildRequires: libevent-devel >= 2.0.10
BuildRequires: libssl-devel glibc-devel ppp-devel

%description
Client for the proprietary Microsoft Secure Socket Tunneling Protocol, SSTP.
Allows connection to a SSTP based VPN as used by employers and some cable
and ADSL service providers.

%package -n libsstp
Summary: Provide development headers for sstp-client
Group: System/Libraries

%description -n libsstp
This package contains the necessary header files for sstp-client development

This package is required to compile plugin's for sstp-client.

%package -n libsstp-devel
Summary: Provide development headers for sstp-client
Group: Development/C
Requires: libsstp = %version-%release
Provides: %name-devel = %version-%release
Obsoletes: %name-devel < %version-%release

%description -n libsstp-devel
This package contains the necessary header files for sstp-client development

This package is required to compile plugin's for sstp-client.

%prep
%setup

%build
%autoreconf
%configure \
    --disable-static \
    --with-libevent=2 \
    --enable-user=sstpc \
    --enable-group=sstpc \
    --with-pppd-auth-notify-support \
    --with-system-ca-path="/etc/pki/tls/certs" \
    --with-pppd-plugin-dir=%_libdir/pppd/%ppp_version \
    --with-runtime-dir="/run/sstpc"
%make_build

%install
%makeinstall_std
install -c -d -m 755 %buildroot%_man8dir
install -c -m 755 sstpc.8 %buildroot%_man8dir

install -c -d -m 755 %buildroot%_runtimedir/sstpc
install -Dpm 644 %SOURCE2 %buildroot%_tmpfilesdir/%name.conf

%pre
%_sbindir/groupadd -r -f sstpc
%_sbindir/useradd -M -r -d %_runtimedir/sstpc -s /bin/false -c "Secure Socket Tunneling Protocol (SSTP) Client" -g sstpc sstpc >/dev/null 2>&1 || :

%files
%doc AUTHORS COPYING DEVELOPERS NEWS README TODO USING
%doc ChangeLog
%_sbindir/sstpc
%_man8dir/sstpc.8*
%_libdir/pppd/%ppp_version/*.so
%dir %attr(755,sstpc,sstpc) %_runtimedir/sstpc
%_tmpfilesdir/%name.conf
%_docdir/%name/sstp-test*
%exclude %_libdir/pppd/%ppp_version/*.la

%files -n libsstp
%_libdir/libsstp_api-0.so

%files -n libsstp-devel
%_libdir/libsstp_api.so
%_includedir/*
%_pkgconfigdir/*.pc

%changelog
* Wed Dec 09 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.21-alt1
- NMU: New version 1.0.21.
- fixes:
  + CVE-2026-138700: Fix HTTP response parsing stack buffer overflow.

* Wed Feb 19 2025 Alexey Shabalin <shaba@altlinux.org> 1.0.20-alt2
- Fix path to system CA path.

* Wed Sep 04 2024 Alexey Shabalin <shaba@altlinux.org> 1.0.20-alt1
- New version 1.0.20.

* Mon Aug 07 2023 Alexey Shabalin <shaba@altlinux.org> 1.0.19-alt1
- 1.0.19

* Tue Oct 02 2018 Alexey Shabalin <shaba@altlinux.org> 1.0.12-alt1
- 1.0.12

* Wed Aug 29 2018 Grigory Ustinov <grenka@altlinux.org> 1.0.11-alt1.1
- NMU: Rebuild with new openssl 1.1.0.

* Mon Jan 09 2017 Alexey Shabalin <shaba@altlinux.ru> 1.0.11-alt1
- 1.0.11

* Tue Aug 25 2015 Alexey Shabalin <shaba@altlinux.ru> 1.0.10-alt1
- 1.0.10

* Mon Jan 19 2015 Alexey Shabalin <shaba@altlinux.ru> 1.0.9-alt3
- rebuild with ppp-2.4.7

* Fri Sep 12 2014 Alexey Shabalin <shaba@altlinux.ru> 1.0.9-alt2
- move tmpfiles conf from /etc to /lib

* Wed Jan 30 2013 Alexey Shabalin <shaba@altlinux.ru> 1.0.9-alt1
- 1.0.9

* Thu Oct 25 2012 Alexey Shabalin <shaba@altlinux.ru> 1.0.8-alt1
- 1.0.8
- add libsstp package
- rename sstp-client to libsstp-devel

* Mon May 21 2012 Alexey Shabalin <shaba@altlinux.ru> 1.0.7-alt1
- 1.0.7

* Wed Mar 07 2012 Alexey Shabalin <shaba@altlinux.ru> 1.0.5-alt1
- initial build for ALT Linux Sisyphus
