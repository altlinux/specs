%define _unpackaged_files_terminate_build 1

%def_enable pskc
%def_enable pam

Name: oath-toolkit
Version: 2.6.16
Release: alt1
Summary: Toolkit for one-time password authentication systems
License: GPLv3+
Group: Security/Networking
Url: http://www.nongnu.org/oath-toolkit/
# git-vcs: https://gitlab.com/oath-toolkit/oath-toolkit.git
Source: %name-%version.tar

BuildRequires: libgcrypt-devel
BuildRequires: pkgconfig(gtk-doc)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: help2man gengetopt
BuildRequires: openssl
%{?_enable_pskc:BuildRequires: pkgconfig(xmlsec1) pkgconfig(xmlsec1-openssl)}
%{?_enable_pam:BuildRequires: libpam-devel}

%description
The OATH Toolkit makes it possible to build one-time password
authentication systems. It contains shared libraries, command line
tools and a PAM module. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238). OATH stands for Open AuTHentication, which is the
organization that specify the algorithms. For managing secret key
files, the Portable Symmetric Key Container (PSKC) format described in
RFC6030 is supported.

%package -n oathtool
Summary: OATH one-time password tool 
License: GPLv3+
Group: Security/Networking

%description -n oathtool
The OATH Toolkit makes it possible to build one-time password
authentication systems. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238).

This subpackage contains OATH one-time password tool.

%package -n pskctool
Summary: Manipulate Portable Symmetric Key Container (PSKC) data.
License: GPLv3+
Group: Security/Networking

%description -n pskctool
The OATH Toolkit makes it possible to build one-time password
authentication systems. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238).

This subpackage contains tool allows you to parse, print, validate,
sign and verify PSKC data.

%package -n pam_oath
Summary: PAM module for pluggable login authentication for OATH
License: GPLv3+
Group: System/Base

%description -n pam_oath
The OATH Toolkit makes it possible to build one-time password
authentication systems.

This subpackage contains a module to integrate OATH into PAM.

%package -n liboath
Summary: Library for Open AuTHentication (OATH) HOTP support
License: LGPLv2.1+
Group: System/Libraries

%description -n liboath
The OATH Toolkit makes it possible to build one-time password
authentication systems. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238).

%package -n liboath-devel
Summary: Development files for the Open AuTHentication (OATH) HOTP support library
License: LGPLv2.1+
Group: Development/C
Requires: liboath = %EVR

%description -n liboath-devel
The OATH Toolkit makes it possible to build one-time password
authentication systems.

This subpackage contains the header files for the HOTP/TOTP library.

%package -n libpskc
Summary: Library for Portable Symmetric Key Container
License: LGPLv2.1+
Group: System/Libraries

%description -n libpskc
The OATH Toolkit makes it possible to build one-time password
authentication systems.

For managing secret key files, the Portable Symmetric Key Container
(PSKC) format described in RFC6030 is supported.

%package -n libpskc-devel
Summary: Development files for the Portable Symmetric Key Container library
License: LGPLv2.1+
Group: Development/C
Requires: libpskc = %EVR

%description -n libpskc-devel
The OATH Toolkit makes it possible to build one-time password
authentication systems.

For managing secret key files, the Portable Symmetric Key Container
(PSKC) format described in RFC6030 is supported.

This subpackage contains the headers for this library.

%prep
%setup
echo %version > .tarball-version
printf "gdoc_MANS =\ngdoc_TEXINFOS =\n" > liboath/man/Makefile.gdoc
printf "gdoc_MANS =\ngdoc_TEXINFOS =\n" > libpskc/man/Makefile.gdoc
touch ChangeLog

%build
%autoreconf
%configure  \
  --with-pam-dir=/%_lib/security \
  %{subst_enable pam} \
  %{subst_enable pskc} \
  --disable-static

# parallel build error ?
%make

%check
%make check

%install
%makeinstall_std

# remove .la files created by libtool
find %buildroot -name "*.la" -exec rm -f {} \;
# remove HTML docs
rm -r %buildroot%_datadir/gtk-doc

%files -n oathtool
%_bindir/oathtool
%_man1dir/oathtool.*

%files -n pam_oath
%doc pam_oath/README
/%_lib/security/pam_oath.so

%files -n liboath
%_libdir/liboath.so.*

%files -n liboath-devel
%_libdir/liboath.so
%_includedir/liboath
%_pkgconfigdir/liboath.pc
%_man3dir/oath_*

%if_enabled pskc
%files -n pskctool
%_bindir/pskctool
%_man1dir/pskctool.*
%_datadir/xml/pskc/

%files -n libpskc
%doc libpskc/README
%_libdir/libpskc.so.*

%files -n libpskc-devel
%_libdir/libpskc.so
%_includedir/pskc
%_pkgconfigdir/libpskc.pc
%_man3dir/pskc_*
%endif

%changelog
* Mon Dec 28 2026 Andrew A. Vasilyev <andy@altlinux.org> 2.6.16-alt1
- 2.6.16

* Tue Nov 03 2026 Andrew A. Vasilyev <andy@altlinux.org> 2.6.15-alt1
- 2.6.15 (fixes: CVE-2026-109117)

* Mon Jun 15 2026 Andrew A. Vasilyev <andy@altlinux.org> 2.6.14-alt2
- build with gcc 14 to fix FTBFS

* Wed Jan 28 2026 Andrew A. Vasilyev <andy@altlinux.org> 2.6.14-alt1
- 2.6.14

* Fri Aug 01 2025 Andrew A. Vasilyev <andy@altlinux.org> 2.6.13-alt1
- 2.6.13
- change building scheme (due to upstream commit e0a496bcf6)

* Sun Apr 27 2025 Andrew A. Vasilyev <andy@altlinux.org> 2.6.12-alt1
- 2.6.12

* Wed Dec 13 2023 Evgeny Sinelnikov <sin@altlinux.org> 2.6.9-alt1
- Update to release 2.6.9 with mutliple fixes and improved libxmlsec compatibility.
- Enable build check tests.

* Fri Feb 12 2021 Alexey Shabalin <shaba@altlinux.org> 2.6.6-alt1
- 2.6.6
- enable build libpskc

* Sun Apr 12 2020 Alexey Shabalin <shaba@altlinux.org> 2.6.2-alt5
- gnulib: fix fseeko with glibc 2.28

* Sun Jun 23 2019 Igor Vlasenko <viy@altlinux.ru> 2.6.2-alt4
- NMU: remove rpm-build-ubt from BR:

* Sat Jun 15 2019 Igor Vlasenko <viy@altlinux.ru> 2.6.2-alt3
- NMU: remove %%ubt from release

* Fri Sep 07 2018 Alexey Shabalin <shaba@altlinux.org> 2.6.2-alt2
- rebuild for aarch64

* Wed Jun 06 2018 Alexey Shabalin <shaba@altlinux.ru> 2.6.2-alt1
- initial build

