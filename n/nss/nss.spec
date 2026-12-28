%define _unpackaged_files_terminate_build 1
%define _libexecdir %prefix/libexec
%define unsupported_bindir %_libexecdir/nss

# disable LTO to avoid ssl_gtest failure
# see https://bugzilla.mozilla.org/show_bug.cgi?id=1890188
%define optflags_lto %nil

Name: nss
Version: 3.135
Release: alt2

Summary: Netscape Network Security Services(NSS)
License: MPL-2.0
Group: System/Libraries
Url: https://firefox-source-docs.mozilla.org/security/nss/index.html
Vcs: https://github.com/nss-dev/nss.git

Source0: %name-%version.tar
Source1: nss.pc.in
Source2: nss-config.in
Source4: nss-db-%version.tar
Source5: setup-nsssysinit.sh
Source6: system-pkcs11.txt

### Start Patches
Patch001: 0001-Disable-test-dbtest-r-w-in-a-readonly-directory.patch
Patch002: 0002-ALT-Disable-flaky-tests.patch
Patch003: 0003-Disable-ssl_policy_pkix_ocsp-test.patch
Patch004: 0004-Derive-certificate-IDs-for-unknown-key-algorithms.patch
### End Patches

BuildRequires: gcc-c++
BuildRequires: chrpath
BuildRequires: zlib-devel
BuildRequires: libsqlite3-devel
BuildRequires: rpm-macros-alternatives
BuildRequires: python3
BuildRequires: gyp
BuildRequires: ninja-build
BuildRequires: libnspr-devel

%description
Network Security Services (NSS) is a set of libraries designed
to support cross-platform development of security-enabled server
applications. Applications built with NSS can support SSL v2
and v3, TLS, PKCS #5, PKCS #7, PKCS #11, PKCS #12, S/MIME,
X.509 v3 certificates, and other security standards.  See:
http://www.mozilla.org/projects/security/pki/nss/overview.html

%package -n libnss
Summary: Netscape Network Security Services(NSS)
Group: System/Libraries

Provides: nss = %EVR
Provides: nss-sysinit
Provides: nss-system-init
Provides: libnss-sysinit = %EVR
Obsoletes: libnss-sysinit

%description -n libnss
Network Security Services (NSS) is a set of libraries designed
to support cross-platform development of security-enabled server
applications. Applications built with NSS can support SSL v2
and v3, TLS, PKCS #5, PKCS #7, PKCS #11, PKCS #12, S/MIME,
X.509 v3 certificates, and other security standards.  See:
http://www.mozilla.org/projects/security/pki/nss/overview.html

%package -n libnss-devel
Summary: NSS development kit
Group: Development/C
Requires: libnss = %EVR

Provides: nss-devel        = %EVR
Provides: nss-pkcs11-devel = %EVR

%description -n libnss-devel
NSS development kit

%package -n libnss-devel-static
Summary: NSS static libraries
Group: Development/C
Requires: libnss-devel = %EVR

Provides: nss-devel-static        = %EVR
Provides: nss-pkcs11-devel-static = %EVR

%description -n libnss-devel-static
NSS development kit (static libs)

%package -n libnss-nssckbi-checkinstall
Summary: Check p11-kit-trust.so and libnssckbi.so compatibility
Group: Security/Networking
Requires: p11-kit-checkinstall

%description -n libnss-nssckbi-checkinstall
During installation check that p11-kit-trust.so and libnssckbi.so are
compatible with each other.
This package intedent to be used in the install check step in the build
system only and should not be installed in the real systems.

%package -n nss-utils
Summary: Netscape Network Security Services Utilities
Group: Development/Other
Requires: libnss = %EVR

Provides: nss-tools

%description -n nss-utils
Netscape Network Security Services Utilities

%prep
%setup
cd nss
%autopatch -p1
%ifarch %e2k
sed -i 's/-Werror/-Wno-error/g' coreconf/{Werror.mk,werror.py}
%endif

%build
mkdir -p bin
export PATH="$PWD/bin:$PATH"
export DIST="$PWD/dist"

ln -s %_bindir/python3 bin/python

%{?_is_lp64:export USE_64=1}

cd nss
CFLAGS="%optflags" \
CXXFLAGS="%optflags" \
./build.sh \
	--dist="$DIST" \
	--gcc \
	--opt \
	--system-nspr \
	--system-sqlite \
	--enable-legacy-db \
	--enable-libpkix \
	#

%install
# Get some variables
DESTDIR="$PWD/dist/Release"
NSPR_VERSION="$(nspr-config --version)"
nss_h="nss/lib/nss/nss.h"
NSS_VMAJOR="$(sed -ne 's,^#define[[:space:]]\+NSS_VMAJOR[[:space:]]\+,,p' "$nss_h")"
NSS_VMINOR="$(sed -ne 's,^#define[[:space:]]\+NSS_VMINOR[[:space:]]\+,,p' "$nss_h")"
NSS_VPATCH="$(sed -ne 's,^#define[[:space:]]\+NSS_VPATCH[[:space:]]\+,,p' "$nss_h")"

# Install NSS libraries
cd dist

# fedora utilities
mkdir -p -- %buildroot%_bindir
for n in \
	certutil cmsutil crlutil modutil nss-policy-check pk12util signver \
	ssltap \
	;
do
	cp -L -- "$DESTDIR/bin/$n" %buildroot%_bindir/
done

# fedora unsupported utilites
mkdir -p -- %buildroot%unsupported_bindir
for n in \
	bltest ecperf fbectest shlibsign atob btoa derdump listsuites \
	ocspclnt pp selfserv strsclnt symkeyutil tstclnt vfyserv \
	vfychain \
	;
do
	cp -L -- "$DESTDIR/bin/$n" %buildroot%unsupported_bindir/
done

mkdir -p -- %buildroot%_libdir
cp -aL "$DESTDIR"/lib/* %buildroot%_libdir
rm -f -- %buildroot%_libdir/*.TOC

# Install NSS headers
# Link: https://bugzilla.mozilla.org/show_bug.cgi?id=1992417#c8
# mkdir -pv %buildroot%_includedir
# cp -aL public/nss %buildroot%_includedir
install -Dt %buildroot%_includedir/nss/ -m644 public/nss/*.h

# Copy some freebl include files we also want
mkdir -p -- %buildroot/%_includedir/nss/private

for n in blapi.h alghmac.h cmac.h; do
    cp -aL private/nss/$n %buildroot/%_includedir/nss/private/$n
done

# Install NSS utils
mkdir -p -- %buildroot%_libdir/pkgconfig

sed -e "s,@libdir@,%_libdir,g" \
    -e "s,@prefix@,%prefix,g" \
    -e "s,@exec_prefix@,%prefix,g" \
    -e "s,@includedir@,%_includedir/nss,g" \
    -e "s,@NSPR_VERSION@,$NSPR_VERSION,g" \
    -e "s,@NSS_VERSION@,%version,g" \
    %SOURCE1 > %buildroot/%_libdir/pkgconfig/nss.pc

sed -e "s,@libdir@,%_libdir,g" \
    -e "s,@prefix@,%prefix,g" \
    -e "s,@exec_prefix@,%prefix,g" \
    -e "s,@includedir@,%_includedir/nss,g" \
    -e "s,@MOD_MAJOR_VERSION@,$NSS_VMAJOR,g" \
    -e "s,@MOD_MINOR_VERSION@,$NSS_VMINOR,g" \
    -e "s,@MOD_PATCH_VERSION@,$NSS_VPATCH,g" \
    %SOURCE2 > %buildroot/%_bindir/nss-config

chmod 755 %buildroot/%_bindir/nss-config

# Add real RPATH
find "%buildroot%_bindir" "%buildroot%_libdir" -type f |
while read f; do
  file "$f" | grep -qs ELF || continue
  if chrpath -l "$f" | fgrep -qs "RPATH="; then
    chrpath -d "$f"
  fi
done

# https://wiki.mozilla.org/NSS_Shared_DB
# https://wiki.mozilla.org/NSS_Shared_DB_Samples
# https://wiki.mozilla.org/NSS_Shared_DB_Howto
# https://wiki.mozilla.org/NSS_Shared_DB_And_LINUX
mkdir -p -- %buildroot/%_sysconfdir/pki/nssdb
tar -x -C %buildroot/%_sysconfdir/pki/nssdb -f %SOURCE4
find %buildroot/%_sysconfdir/pki/nssdb -name 'blank-*.db' -printf '%%h %%f\n' |
while read p n; do
	mv -f -- "$p/$n" "$p/${n##blank-}"
done

install -p -m755 %SOURCE5 %buildroot/%_bindir/setup-nsssysinit.sh
install -p -m644 %SOURCE6 %buildroot/%_sysconfdir/pki/nssdb/pkcs11.txt

# alternatives
mkdir -p -- %buildroot/%_libdir/nss
mv -- %buildroot/%_libdir/libnssckbi.so %buildroot/%_libdir/nss/libnssckbi.so

mkdir -p -- %buildroot/%_altdir
cat >%buildroot/%_altdir/libnssckbi-nss <<EOF
%_libdir/libnssckbi.so	%_libdir/nss/libnssckbi.so	10
EOF

%check
pushd nss/tests
./all.sh
popd

%files -n nss-utils
%_bindir/*
%unsupported_bindir
%exclude %_bindir/setup-nsssysinit.sh
%exclude %_bindir/nss-config

%files -n libnss
%_altdir/libnssckbi-nss
%_libdir/*.so*
%_libdir/*.chk
%_libdir/nss
%dir %_sysconfdir/pki/nssdb
%config(noreplace) %_sysconfdir/pki/nssdb/cert8.db
%config(noreplace) %_sysconfdir/pki/nssdb/key3.db
%config(noreplace) %_sysconfdir/pki/nssdb/secmod.db
%config(noreplace) %_sysconfdir/pki/nssdb/cert9.db
%config(noreplace) %_sysconfdir/pki/nssdb/key4.db
%config(noreplace) %_sysconfdir/pki/nssdb/pkcs11.txt
%_bindir/setup-nsssysinit.sh

%files -n libnss-devel
%_bindir/nss-config
%dir %_includedir/nss
%_includedir/nss
%_libdir/pkgconfig/*

%files -n libnss-devel-static
%_libdir/*.a

%files -n libnss-nssckbi-checkinstall

%changelog
* Mon Dec 28 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.135-alt2
- Restore import of certificates with unknown key algorithms (Closes: 61235).

* Tue Dec 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.135-alt1
- New version.
- Drop the superseded patch for certificates with unknown key algorithms.
- Drop signtool from the package after its removal in NSS 3.134.
- Certificate Authority Changes:
  + Remove CN=Buypass Class 2 Root CA
  + Remove CN=Buypass Class 3 Root CA
  + Turn off email trust for CN=DigiCert Global Root G2
  + Turn off email trust for CN=DigiCert Global Root G3
  + Turn off email trust for CN=emSign Root CA - G1
  + Turn off email trust for CN=IdenTrust Commercial Root CA 1
  + Turn off email trust for CN=UCA Global G2 Root
  + Turn off website trust for CN=Certigna Root CA
  + Turn off website trust for CN=QuoVadis Root CA 1 G3
  + Turn off website trust for CN=QuoVadis Root CA 3 G3
  + Distrust website certificates issued after 2026-08-06 for CN=Autoridad de Certificacion Firmaprofesional CIF A62634068
  + Distrust website certificates issued after 2026-09-14 for CN=DigiCert Trusted Root G4
  + Distrust website certificates issued after 2026-11-16 for CN=emSign Root CA - G1

* Wed Nov 11 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.133-alt1
- New version.

* Sun Nov 01 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.132-alt3
- Accept certificates with unknown key algorithms (Closes: 61235).

* Tue Oct 27 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.132-alt2
- Make signver -A exit with 0 on success (Closes: 61223).

* Thu Oct 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.132-alt1
- New version.
- Certificate Authority Changes:
  + Remove CN=emSign ECC Root CA - C3
  + Remove CN=emSign ECC Root CA - G3
  + Remove CN=emSign Root CA - C1

* Thu Oct 15 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.131-alt1
- New version.

* Wed Sep 30 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.130-alt1
- New version.

* Thu Sep 17 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.129-alt1
- New version.
- Certificate Authority Changes:
  + Distrust website certificates issued after 2026-04-15 for CN=Izenpe.com

* Mon Sep 07 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.128-alt1
- New version.

* Wed Aug 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.127-alt1
- New version.

* Wed Jul 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.126-alt1
- New version.
- Certificate Authority Changes:
  + Add CN=SECOM SMIME RSA Root CA 2024
  + Add CN=SECOM TLS ECC Root CA 2024
  + Add CN=SECOM TLS RSA Root CA 2024
  + Add CN=SecureSign Root CA16
  + Add CN=Telia EC Email Root CA v3
  + Add CN=Telia EC TLS Root CA v3
  + Add CN=Telia RSA Email Root CA v3
  + Add CN=Telia RSA TLS Root CA v3
  + Remove CN=Entrust Root Certification Authority,OU="(c) 2006 Entrust, Inc.",OU=www.entrust.net/CPS is incorporated by reference
  + Remove CN=SecureSign Root CA12
  + Remove OU=ePKI Root Certification Authority

* Tue May 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.124-alt1
- New version.

* Fri May 08 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.123.1-alt1
- New version.

* Wed Apr 22 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.123-alt1
- New version (3.123).
- Certificate Authority Changes:
  + Remove CN=AffirmTrust Commercial
  + Remove CN=AffirmTrust Networking
  + Remove CN=AffirmTrust Premium ECC
  + Remove CN=AffirmTrust Premium
  + Remove CN=FIRMAPROFESIONAL CA ROOT-A WEB,OID.2.5.4.97=VATES-A62634068
  + Remove CN=GLOBALTRUST 2020
  + Remove CN=Secure Global CA
  + Remove CN=SecureTrust CA
  + Remove CN=TeliaSonera Root CA v1
  + Remove CN=Trustwave Global Certification Authority
  + Remove CN=Trustwave Global ECC P256 Certification Authority
  + Remove CN=Trustwave Global ECC P384 Certification Authority
  + Add CN=TWCA Global Root CA,OU=Root CA
  + Remove CN=TWCA Global Root CA,OU=Root CA
  + Remove CN=XRamp Global Certification Authority
  + Remove OU=certSIGN ROOT CA

* Thu Mar 26 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.122-alt1
- New version (3.122).

* Wed Feb 25 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.121-alt1
- New version (3.121).
- Certificate Authority Changes:
  + Add CN=e-Szigno TLS Root CA 2023,OID.2.5.4.97=VATHU-23584497

* Mon Jan 19 2026 Ajrat Makhmutov <rauty@altlinux.org> 3.120-alt1
- New version (3.120).

* Sat Dec 06 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.119-alt1
- New version (3.119).

* Sun Nov 23 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.118.1-alt1
- New version (3.118.1).
- Certificate Authority Changes:
  + Remove CN=CommScope Public Trust ECC Root-01
  + Remove CN=CommScope Public Trust ECC Root-02
  + Remove CN=CommScope Public Trust RSA Root-01
  + Remove CN=CommScope Public Trust RSA Root-02

* Sat Oct 11 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.117-alt1
- New version (3.117).
- Fix FTBFS in mozilla products.
- Certificate Authority Changes:
  + Add CN=OISTE Client Root ECC G1
  + Add CN=OISTE Client Root RSA G1
  + Add CN=OISTE Server Root ECC G1
  + Add CN=OISTE Server Root RSA G1

* Sat Sep 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.116-alt1
- New version (3.116).

* Mon Sep 08 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.115.1-alt1
- New version (3.115.1).
- Certificate Authority Changes:
  + Remove CN=DigiNotar Root CA

* Tue Jul 29 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.114-alt1
- New version (3.114).
- Certificate Authority Changes:
  + Remove CN=Baltimore CyberTrust Root,OU=CyberTrust
  + Add CN=SwissSign RSA SMIME Root CA 2022 - 1
  + Add CN=SwissSign RSA TLS Root CA 2022 - 1
  + Add CN=TrustAsia SMIME ECC Root CA
  + Add CN=TrustAsia SMIME RSA Root CA
  + Add CN=TrustAsia TLS ECC Root CA
  + Add CN=TrustAsia TLS RSA Root CA

* Sat Jul 05 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.113.1-alt1
- New version (3.113.1).

* Thu Jun 26 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.113-alt1
- New version (3.113).

* Sat Jun 07 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.112-alt1
- New version (3.112).

* Mon May 12 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.111-alt1
- New version (3.111).

* Mon May 05 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.110-alt1
- New version (3.110).

* Mon Mar 03 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.109-alt1
- New version (3.109).

* Mon Feb 10 2025 Ajrat Makhmutov <rauty@altlinux.org> 3.108-alt1
- New version (3.108).
- Certificate Authority Changes:
  + Add CN=D-TRUST BR Root CA 2 2023
  + Add CN=D-TRUST EV Root CA 2 2023
  + Remove CN=SwissSign Silver CA - G2

* Tue Dec 10 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.107-alt1
- New version (3.107).
- Certificate Authority Changes:
  + Remove CN=SecureSign RootCA11
  + Remove CN=Security Communication RootCA3

* Fri Oct 25 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.106-alt1
- New version (3.106).

* Sat Sep 28 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.105-alt1
- New version (3.105).

* Sat Sep 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.104-alt1
- New version (3.104).

* Fri Aug 02 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.103-alt1
- New version (3.103).

* Fri Jul 26 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.102.1-alt1
- New version (3.102.1).

* Fri Jul 05 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.102-alt1
- New version (3.102).

* Mon Jul 01 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.101.1-alt1
- New version (3.101.1).

* Sat Jun 08 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.101-alt1
- New version (3.101).
- Certificate Authority Changes:
  + Add CN=FIRMAPROFESIONAL CA ROOT-A WEB,OID.2.5.4.97=VATES-A62634068

* Tue May 14 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.100-alt1
- New version (3.100).

* Fri Apr 05 2024 Ajrat Makhmutov <rauty@altlinux.org> 3.99-alt1
- New version (3.99).
- Build with debuginfo (closes: 49756).

* Sat Feb 24 2024 Alexey Gladkov <legion@altlinux.ru> 3.98-alt1
- New version (3.98).
- Certificate Authority Changes:
  + Add CN=D-Trust SBR Root CA 1 2022
  + Add CN=D-Trust SBR Root CA 2 2022
  + Add CN=Telekom Security SMIME ECC Root 2021
  + Add CN=Telekom Security SMIME RSA Root 2023
  + Add CN=Telekom Security TLS ECC Root 2020
  + Add CN=Telekom Security TLS RSA Root 2023

* Wed Dec 20 2023 Alexey Gladkov <legion@altlinux.ru> 3.96.1-alt1
- New version (3.96.1).
- Certificate Authority Changes:
  + Add CN=CommScope Public Trust ECC Root-01
  + Add CN=CommScope Public Trust ECC Root-02
  + Add CN=CommScope Public Trust RSA Root-01
  + Add CN=CommScope Public Trust RSA Root-02
  + Add CN=TrustAsia Global Root CA G3
  + Add CN=TrustAsia Global Root CA G4
  + Remove CN=Autoridad de Certificacion Firmaprofesional CIF A62634068,C=ES
  + Remove CN=Chambers of Commerce Root - 2008
  + Remove CN=Global Chambersign Root - 2008
  + Remove CN=Symantec Class 1 Public Primary Certification Authority - G6,OU=Symantec Trust Network
  + Remove CN=Symantec Class 2 Public Primary Certification Authority - G6,OU=Symantec Trust Network
  + Remove CN=TrustCor ECA-1,OU=TrustCor Certificate Authority
  + Remove CN=TrustCor RootCert CA-1,OU=TrustCor Certificate Authority
  + Remove CN=TrustCor RootCert CA-2,OU=TrustCor Certificate Authority
  + Remove CN=VeriSign Class 1 Public Primary Certification Authority - G3,OU="(c) 1999 VeriSign, Inc. - For authorized use only",OU=VeriSign Trust Network
  + Remove CN=VeriSign Class 2 Public Primary Certification Authority - G3,OU="(c) 1999 VeriSign, Inc. - For authorized use only",OU=VeriSign Trust Network

* Tue Oct 03 2023 Alexey Gladkov <legion@altlinux.ru> 3.94.0-alt1
- New version (3.94).

* Tue Sep 26 2023 Alexey Gladkov <legion@altlinux.ru> 3.93.0-alt1
- New version (3.93).

* Mon Jul 31 2023 Alexey Gladkov <legion@altlinux.ru> 3.92.0-alt1
- New version (3.92).
- Certificate Authority Changes:
  + Add CN=Atos TrustedRoot Root CA ECC G2 2020
  + Add CN=Atos TrustedRoot Root CA RSA G2 2020
  + Add CN=LAWtrust Root CA2 (4096)
  + Add CN=SSL.com Client ECC Root CA 2022
  + Add CN=SSL.com Client RSA Root CA 2022
  + Add CN=SSL.com TLS ECC Root CA 2022
  + Add CN=SSL.com TLS RSA Root CA 2022
  + Add CN=Sectigo Public Email Protection Root E46
  + Add CN=Sectigo Public Email Protection Root R46
  + Add CN=Sectigo Public Server Authentication Root E46
  + Add CN=Sectigo Public Server Authentication Root R46
  + Remove CN=Chambers of Commerce Root,OU=http://www.chambersign.org
  + Remove CN=E-Tugra Certification Authority,OU=E-Tugra Sertifikasyon Merkezi
  + Remove CN=E-Tugra Global Root CA ECC v3,OU=E-Tugra Trust Center
  + Remove CN=E-Tugra Global Root CA RSA v3,OU=E-Tugra Trust Center
  + Remove CN=Hongkong Post Root CA 1

* Mon Jul 03 2023 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 3.90.0-alt2.1
- Fixed build for Elbrus.

* Fri Jun 16 2023 Alexey Gladkov <legion@altlinux.ru> 3.90.0-alt2
- Fix unconditional use of adcxq causes SIGILL with nss-3.90.

* Mon Jun 12 2023 Alexey Gladkov <legion@altlinux.ru> 3.90.0-alt1
- New version (3.90).
- Certificate Authority Changes:
  + Add CN=BJCA Global Root CA1
  + Add CN=BJCA Global Root CA2

* Wed Apr 12 2023 Alexey Gladkov <legion@altlinux.ru> 3.89.0-alt1
- New version (3.89).

* Mon Feb 13 2023 Alexey Gladkov <legion@altlinux.ru> 3.88.1-alt1
- New version (3.88.1).

* Wed Dec 14 2022 Alexey Gladkov <legion@altlinux.ru> 3.86-alt1
- New version (3.86).
- Set nssckbi version number to 2.60.
- Certificate Authority Changes:
  + Remove CN=EC-ACC
  + Remove CN=Network Solutions Certificate Authority
  + Remove CN=Staat der Nederlanden EV Root CA
  + Remove CN=SwissSign Platinum CA - G2

* Thu Nov 24 2022 Alexey Gladkov <legion@altlinux.ru> 3.85-alt1
- New version (3.85).

* Thu Oct 13 2022 Alexey Gladkov <legion@altlinux.ru> 3.84-alt1
- New version (3.84).

* Thu Sep 15 2022 Alexey Gladkov <legion@altlinux.ru> 3.83-alt1
- New version (3.83).
- Certificate Authority Changes:
  + Add CN=DIGITALSIGN GLOBAL ROOT ECDSA CA
  + Add CN=DIGITALSIGN GLOBAL ROOT RSA CA
  + Add CN=Security Communication ECC RootCA1
  + Add CN=Security Communication RootCA3
  + Remove CN=Global Chambersign Root

* Tue Sep 06 2022 Alexey Gladkov <legion@altlinux.ru> 3.82-alt1
- New version (3.82).

* Fri Jul 22 2022 Alexey Gladkov <legion@altlinux.ru> 3.81-alt1
- New version (3.81).
- Certificate Authority Changes:
  + Add CN=Certainly Root E1
  + Add CN=Certainly Root R1
  + Add CN=DigiCert SMIME ECC P384 Root G5
  + Add CN=DigiCert SMIME RSA4096 Root G5
  + Add CN=DigiCert TLS ECC P384 Root G5
  + Add CN=DigiCert TLS RSA4096 Root G5
  + Add CN=E-Tugra Global Root CA ECC v3
  + Add CN=E-Tugra Global Root CA RSA v3
  + Remove CN=Hellenic Academic and Research Institutions RootCA 2011

* Wed Jun 08 2022 Alexey Gladkov <legion@altlinux.ru> 3.79-alt1
- New version (3.79).

* Thu Apr 28 2022 Alexey Gladkov <legion@altlinux.ru> 3.78-alt1
- New version (3.78).

* Fri Apr 01 2022 Alexey Gladkov <legion@altlinux.ru> 3.77-alt1
- New version (3.77).
- Certificate Authority Changes:
  + Add CN=Telia Root CA v2
  + Add CN=D-TRUST BR Root CA 1 2020
  + Add CN=D-TRUST EV Root CA 1 2020
  + Remove CN=DigiNotar PKIoverheid CA Organisatie - G2
  + Remove CN=Trustwave Organization Issuing CA, Level 2
  + Remove TURKTRUST Mis-issued Intermediate CA 1
  + Remove TURKTRUST Mis-issued Intermediate CA 2

* Tue Mar 08 2022 Alexey Gladkov <legion@altlinux.ru> 3.76-alt1
- New version (3.76).

* Wed Feb 09 2022 Alexey Gladkov <legion@altlinux.ru> 3.75-alt1
- New version (3.75).

* Fri Jan 07 2022 Alexey Gladkov <legion@altlinux.ru> 3.74-alt1
- New version (3.74).
- Certificate Authority Changes:
  + Add HiPKI Root CA - G1
  + Add ISRG Root X2
  + Add vTrus Root CA
  + Add vTrus ECC Root CA
  + Add Autoridad de Certificacion Firmaprofesional CIF A62634068
  + Remove DST Root CA X3
  + Remove GlobalSign Root CA - R2
  + Remove Cybertrust Global Root
  + Replace GlobalSign ECC Root CA - R4
  + Replace GTS Root R1
  + Replace GTS Root R2
  + Replace GTS Root R3
  + Replace GTS Root R4

* Wed Dec 01 2021 Alexey Gladkov <legion@altlinux.ru> 3.73-alt1
- New version (3.73).
- Security fixes:
  + CVE-2021-43527: Heap overflow in NSS when verifying DSA/RSA-PSS DER-encoded signatures

* Thu Nov 11 2021 Alexey Gladkov <legion@altlinux.ru> 3.72-alt2
- nss-utils: Install utilities used by fedora and opensuse (ALT#41317).

* Tue Nov 02 2021 Alexey Gladkov <legion@altlinux.ru> 3.72-alt1
- New version (3.72).

* Wed Oct 06 2021 Alexey Gladkov <legion@altlinux.ru> 3.71-alt1
- New version (3.71).
- Certificate Authority Changes:
  + Add CN=HARICA TLS RSA Root CA 2021
  + Add CN=HARICA TLS ECC Root CA 2021
  + Add CN=HARICA Client RSA Root CA 2021
  + Add CN=HARICA Client ECC Root CA 2021
  + Add CN=TunTrust Root CA

* Tue Sep 07 2021 Alexey Gladkov <legion@altlinux.ru> 3.69.1-alt1
- New version (3.69.1).

* Tue Aug 10 2021 Alexey Gladkov <legion@altlinux.ru> 3.69.0-alt1
- New version (3.69).

* Sat Jul 17 2021 Gleb F-Malinovskiy <glebfm@altlinux.org> 3.66.0-alt2
- Backported upstream fixes for POWER AES-GCM Vector Acceleration (ALT#40510)
  (MBZ#1566124).
- Enabled testsuite.

* Thu Jun 03 2021 Alexey Gladkov <legion@altlinux.ru> 3.66.0-alt1
- New version (3.66).
- Certificate Authority Changes:
  + Add CN=GLOBALTRUST 2020
  + Add CN=ANF Secure Server Root CA
  + Add CN=Certum EC-384 CA
  + Add CN=Certum Trusted Root CA
  + Remove OU=Trustis FPS Root CA
  + Remove CN=QuoVadis Root Certification Authority
  + Remove CN=Sonera Class2 CA

* Wed Mar 24 2021 Alexey Gladkov <legion@altlinux.ru> 3.63.0-alt1
- New version (3.63).
- Certificate Authority Changes:
  + Add CN=GlobalSign Secure Mail Root R45
  + Add CN=GlobalSign Secure Mail Root E45
  + Add CN=GlobalSign Root R46
  + Add CN=GlobalSign Root E46
  + Add CN=AC RAIZ FNMT-RCM SERVIDORES SEGUROS
  + Remove CN=GeoTrust Primary Certification Authority - G2
  + Remove CN=VeriSign Universal Root Certification Authority
  + Turn off Websites trust bit for "Staat der Nederlanden Root CA - G3"
  + Turn off Websites trust bit for "Chambers of Commerce Root - 2008"
  + Turn off Websites trust bit for "Global Chambersign Root - 2008"

* Wed Jan 27 2021 Alexey Gladkov <legion@altlinux.ru> 3.61.0-alt1
- New version (3.61).
- Certificate Authority Changes:
  + Add CN=NAVER Global Root Certification Authority
  + Remove CN=GeoTrust Global CA
  + Remove CN=GeoTrust Primary Certification Authority
  + Remove CN=GeoTrust Primary Certification Authority - G3
  + Remove CN=GeoTrust Universal CA
  + Remove CN=GeoTrust Universal CA 2
  + Remove CN=VeriSign Class 3 Public Primary Certification Authority - G4
  + Remove CN=VeriSign Class 3 Public Primary Certification Authority - G5
  + Remove CN=thawte Primary Root CA
  + Remove CN=thawte Primary Root CA - G2
  + Remove CN=thawte Primary Root CA - G3

* Sat Dec 26 2020 Alexey Gladkov <legion@altlinux.ru> 3.59.1-alt1
- New version (3.59.1).

* Tue Nov 17 2020 Alexey Gladkov <legion@altlinux.ru> 3.59.0-alt1
- New version (3.59).

* Thu Oct 29 2020 Stanislav Levin <slev@altlinux.org> 3.58.0-alt2
- Backported fix for MBZ#1672703.

* Thu Oct 22 2020 Alexey Gladkov <legion@altlinux.ru> 3.58.0-alt1
- New version (3.58).
- Security fixes:
  + CVE-2020-25648: Tighten CCS handling for middlebox compatibility mode
- Certificate Authority Changes:
  + Add CN=Trustwave Global Certification Authority
  + Add CN=Trustwave Global ECC P256 Certification Authority
  + Add CN=Trustwave Global ECC P384 Certification Authority
  + Remove CN=EE Certification Centre Root CA
  + Remove O=Government Root Certification Authority; C=TW
  + Modify CN=OISTE WISeKey Global Root GA CA

* Tue Sep 08 2020 Alexey Gladkov <legion@altlinux.ru> 3.56.0-alt1
- New version (3.56).

* Thu Jul 30 2020 Alexey Gladkov <legion@altlinux.ru> 3.55.0-alt1
- New version (3.55).
- Security fixes:
  + CVE-2020-6829, CVE-2020-12400: Replace P384 and P521 with new, verifiable implementations from Fiat-Crypto and ECCKiila.
  + CVE-2020-12401: Remove unnecessary scalar padding.
  + CVE-2020-12403: Explicitly disable multi-part ChaCha20 (which was not functioning correctly) and more strictly enforce tag length.

* Mon Jun 29 2020 Alexey Gladkov <legion@altlinux.ru> 3.54.0-alt1
- New version (3.54).
- Merge libnss and libnss-sysinit.
- Certificate Authority Changes:
  + Add CN = certSIGN Root CA G2
  + Add CN = e-Szigno Root CA 2017
  + Add CN = Microsoft ECC Root Certificate Authority 2017
  + Add CN = Microsoft RSA Root Certificate Authority 2017
  + Remove CN = AddTrust Class 1 CA Root
  + Remove CN = AddTrust External CA Root
  + Remove CN = LuxTrust Global Root 2
  + Remove CN = Staat der Nederlanden Root CA - G2
  + Remove CN = Symantec Class 2 Public Primary Certification Authority - G4
  + Remove CN = Symantec Class 1 Public Primary Certification Authority - G4
  + Remove CN = VeriSign Class 3 Public Primary Certification Authority - G3

* Wed Jun 24 2020 Alexey Gladkov <legion@altlinux.ru> 3.53.0-alt4
- Enable an RFC3280 compliant certificate path validation library (ALT#38636).

* Wed Jun 10 2020 Alexey Gladkov <legion@altlinux.ru> 3.53.0-alt3
- Fix build with nss headers and -Werror=strict-prototypes (ALT#38597).

* Mon Jun 08 2020 Alexey Gladkov <legion@altlinux.ru> 3.53.0-alt2
- Enable NSS legacy DBM type (ALT#38590).

* Thu Jun 04 2020 Alexey Gladkov <legion@altlinux.ru> 3.53.0-alt1
- New version (3.53).
- Security fixes:
  + CVE-2020-12399 - Force a fixed length for DSA exponentiation

* Wed May 06 2020 Alexey Gladkov <legion@altlinux.ru> 3.52.0-alt1
- New version (3.52).
- Stop pulling in nss-pem automatically, packages that need it should depend on it.

* Sat Mar 14 2020 Alexey Gladkov <legion@altlinux.ru> 3.51.0-alt1
- New version (3.51).

* Fri Feb 14 2020 Alexey Gladkov <legion@altlinux.ru> 3.49.2-alt1
- New version (3.49.2).

* Thu Jan 23 2020 Alexey Gladkov <legion@altlinux.ru> 3.49.1-alt1
- New version (3.49.1).
- Security fixes:
  + CVE-2019-17023: Additional HRR Tests
- Certificate Authority Changes:
  + Add Entrust Root Certification Authority - G4 Cert

* Mon Dec 02 2019 Alexey Gladkov <legion@altlinux.ru> 3.47.1-alt1
- New version (3.47.1).
- Security fixes:
  + CVE-2019-11745: EncryptUpdate should use maxout, not block size.

* Mon Oct 28 2019 Alexey Gladkov <legion@altlinux.ru> 3.47.0-alt1
- New version (3.47).
- Update license tag.

* Tue Sep 10 2019 Alexey Gladkov <legion@altlinux.ru> 3.46.0-alt1
- New version (3.46).
- Certificate Authority Changes:
  + Remove CN = Swisscom Root CA 2
  + Remove CN = Class 2 Primary CA
  + Remove CN = Class 2 Primary CA
  + Remove CN = Deutsche Telekom Root CA 2

* Thu Jul 11 2019 Alexey Gladkov <legion@altlinux.ru> 3.45.0-alt1
- New version (3.45).

* Wed May 22 2019 Alexey Gladkov <legion@altlinux.ru> 3.44.0-alt1
- New version (3.44).

* Tue May 14 2019 Gleb F-Malinovskiy <glebfm@altlinux.org> 3.43.0-alt2
- Use %%_is_lp64 macro to determine if arch is 64-bit.

* Sun Mar 31 2019 Alexey Gladkov <legion@altlinux.ru> 3.43.0-alt1
- New version (3.43).

* Fri Feb 01 2019 Alexey Gladkov <legion@altlinux.ru> 3.42.1-alt1
- New version (3.42.1).

* Thu Dec 20 2018 Alexey Gladkov <legion@altlinux.ru> 3.40.1-alt1
- New version (3.40.1).

* Mon Nov 12 2018 Alexey Gladkov <legion@altlinux.ru> 3.40.0-alt1
- New version (3.40).

* Sun Sep 09 2018 Alexey Gladkov <legion@altlinux.ru> 3.39.0-alt1
- New version (3.39).

* Tue Jul 03 2018 Alexey Gladkov <legion@altlinux.ru> 3.38.0-alt1
- New version (3.38).

* Thu Jun 07 2018 Alexey Gladkov <legion@altlinux.ru> 3.36.4-alt1
- New version (3.36.4).

* Thu May 17 2018 Alexey Gladkov <legion@altlinux.ru> 3.36.1-alt1
- New version (3.36.1).

* Wed Mar 21 2018 Alexey Gladkov <legion@altlinux.ru> 3.36.0-alt1
- New version (3.36).

* Fri Jan 12 2018 Alexey Gladkov <legion@altlinux.ru> 3.34.1-alt3
- Fix the alteranatives file.

* Fri Dec 29 2017 Alexey Gladkov <legion@altlinux.ru> 3.34.1-alt2
- Add the alteranatives file for libnssckbi.so.
- Add libnss-nssckbi-checkinstall subpackage.

* Sat Dec 23 2017 Alexey Gladkov <legion@altlinux.ru> 3.34.1-alt1
- New version (3.34.1).
- Remove obsolete nss-alt-ssl-addon-certs.txt.

* Sun Oct 08 2017 Alexey Gladkov <legion@altlinux.ru> 3.33.0-alt1
- New version (3.33).

* Fri Aug 25 2017 Alexey Gladkov <legion@altlinux.ru> 3.32.0-alt1
- New version (3.32).

* Wed Jul 12 2017 Alexey Gladkov <legion@altlinux.ru> 3.31.0-alt1
- New version (3.31).

* Wed Mar 15 2017 Alexey Gladkov <legion@altlinux.ru> 3.30.0-alt1
- New version (3.30).

* Mon Jan 30 2017 Alexey Gladkov <legion@altlinux.ru> 3.28.1-alt1
- New version (3.28.1).

* Fri Oct 21 2016 Alexey Gladkov <legion@altlinux.ru> 3.27.1-alt1
- New version (3.27.1).

* Mon Aug 15 2016 Alexey Gladkov <legion@altlinux.ru> 3.26.0-alt1
- New version (3.26).

* Fri Jun 10 2016 Alexey Gladkov <legion@altlinux.ru> 3.24.0-alt1
- New version (3.24).

* Mon Mar 21 2016 Alexey Gladkov <legion@altlinux.ru> 3.23.0-alt1
- New version (3.23).
- Add tstclnt and vfyserv (ALT#31803)
- Disable SSL2.

* Wed Feb 10 2016 Alexey Gladkov <legion@altlinux.ru> 3.22.0-alt1
- New version (3.22.0).

* Fri Jan 08 2016 Alexey Gladkov <legion@altlinux.ru> 3.20.2-alt1
- New version (3.20.2).

* Thu Nov 05 2015 Alexey Gladkov <legion@altlinux.ru> 3.20.1-alt1
- New version (3.20.1).

* Sat Jul 25 2015 Alexey Gladkov <legion@altlinux.ru> 3.19.2-alt1
- New version (3.19.2).

* Mon May 18 2015 Alexey Gladkov <legion@altlinux.ru> 3.19.0-alt1
- New version (3.19.0).

* Mon Apr 06 2015 Alexey Gladkov <legion@altlinux.ru> 3.18.0-alt1
- New version (3.18.0).

* Sun Mar 08 2015 Alexey Gladkov <legion@altlinux.ru> 3.17.4-alt1
- New version (3.17.4).

* Mon Nov 17 2014 Alexey Gladkov <legion@altlinux.ru> 3.17.2-alt1
- New version (3.17.2).

* Wed Sep 24 2014 Alexey Gladkov <legion@altlinux.ru> 3.17.1-alt1
- New version (3.17.1).

* Mon Jun 30 2014 Alexey Gladkov <legion@altlinux.ru> 3.16.2-alt1
- New version (3.16.2).

* Sat May 10 2014 Alexey Gladkov <legion@altlinux.ru> 3.16.1-alt1
- New version (3.16.1).

* Thu Feb 06 2014 Alexey Gladkov <legion@altlinux.ru> 3.15.4-alt1
- New version (3.15.4).

* Wed Nov 20 2013 Alexey Gladkov <legion@altlinux.ru> 3.15.3-alt1
- New version (3.15.3).

* Thu Sep 26 2013 Alexey Gladkov <legion@altlinux.ru> 3.15.2-alt1
- New version (3.15.2).

* Fri Aug 09 2013 Alexey Gladkov <legion@altlinux.ru> 3.15.1-alt1
- New version (3.15.1).

* Wed Apr 10 2013 Alexey Gladkov <legion@altlinux.ru> 3.14.3-alt1
- New version (3.14.3).

* Thu Feb 14 2013 Alexey Gladkov <legion@altlinux.ru> 3.14.2-alt1
- New version (3.14.2).

* Fri Jan 11 2013 Alexey Gladkov <legion@altlinux.ru> 3.14.1-alt1
- New version (3.14.1).

* Tue Aug 28 2012 Alexey Gladkov <legion@altlinux.ru> 3.13.6-alt1
- New version (3.13.6).

* Mon May 07 2012 Alexey Gladkov <legion@altlinux.ru> 3.13.4-alt2
- Update external patches.
- Protect against calls before nss_init (ALT#27300).

* Wed Apr 18 2012 Alexey Gladkov <legion@altlinux.ru> 3.13.4-alt1
- New version (3.13.4).

* Thu Jan 12 2012 Alexey Gladkov <legion@altlinux.ru> 3.13.1-alt2
- Fix "__GNUC_MINOR" is not defined (ALT#26809).

* Mon Jan 02 2012 Alexey Gladkov <legion@altlinux.ru> 3.13.1-alt1
- New version (3.13.1).

* Tue Sep 06 2011 Alexey Gladkov <legion@altlinux.ru> 3.12.11-alt3
- Better coverage for DigiNotarGate in NSS.

* Tue Sep 06 2011 Alexey Gladkov <legion@altlinux.ru> 3.12.11-alt2
- Dis-trust DigiNotar root certificate.

* Wed Aug 17 2011 Alexey Gladkov <legion@altlinux.ru> 3.12.11-alt1
- New version (3.12.11).

* Thu Mar 10 2011 Alexey Gladkov <legion@altlinux.ru> 3.12.9.0-alt2
- Apply fedora patches.
- Rebuilt to enable proper debuginfo.

* Fri Feb 25 2011 Alexey Gladkov <legion@altlinux.ru> 3.12.9.0-alt1
- New version (3.12.9).

* Mon Oct 25 2010 Alexey Gladkov <legion@altlinux.ru> 3.12.8.0-alt1
- New version (3.12.8).
- Add libnss-sysinit subpackage.

* Tue Jun 01 2010 Alexey Gladkov <legion@altlinux.ru> 3.12.7.0-alt1.20100601
- New cvs snapshot 3.12.7.0 20100601.

* Sun Mar 28 2010 Alexey Gladkov <legion@altlinux.ru> 3.12.7.0-alt1.20100328
- New cvs snapshot 3.12.7.0 20100328.

* Thu Feb 18 2010 Alexey Gladkov <legion@altlinux.ru> 3.12.6.0-alt1.20100218
- New cvs snapshot 3.12.6.0 20100218.

* Sat Jan 16 2010 Alexey Gladkov <legion@altlinux.ru> 3.12.6.0-alt1.20100116
- New cvs snapshot 3.12.6.0 20100116.

* Wed Nov 11 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.5.0-alt3.20091106
- Change requires.

* Mon Nov 09 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.5.0-alt2.20091106
- Use system sqlite3 (again).

* Fri Nov 06 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.5.0-alt1.20091106
- New cvs snapshot 3.12.5.0 20091106.

* Sun Nov 01 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.5.0-alt1.20091101
- New cvs snapshot 3.12.5.0 20091101.

* Fri Sep 18 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.5.0-alt1.20090918
- New cvs snapshot 3.12.5.0 20090918.

* Mon Aug 31 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.5.0-alt1.20090831
- New cvs snapshot 3.12.5.0 20090831.

* Tue Jun 30 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.4.1-alt1.20090630
- New cvs snapshot 3.12.4.1 20090630.

* Mon Jun 01 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.4.1-alt1.20090601
- New cvs snapshot 3.12.4.1 20090601.

* Mon Apr 20 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.4-alt1.20090421
- New cvs snapshot 3.12.4 20090421.

* Thu Mar 05 2009 Alexey Gladkov <legion@altlinux.ru> 3.12.3-alt1.20090305
- New cvs snapshot 3.12.3 20090305.
- Use mozsqlite3.

* Tue Nov 18 2008 Alexey Gladkov <legion@altlinux.ru> 3.12.3-alt1.20081117
- New cvs snapshot 3.12.3 20081117.

* Sat Jun 28 2008 Alexey Gladkov <legion@altlinux.ru> 3.12.1-alt1.20080628
- New cvs snapshot 3.12.1 20080628.

* Tue May 13 2008 Alexey Gladkov <legion@altlinux.ru> 3.12.1-alt1.20080513
- New version (3.12.1 beta).

* Fri Mar 28 2008 Alexey Gladkov <legion@altlinux.ru> 3.12-alt1.20080328
- New cvs snapshot 3.12 20080328.

* Sun Mar 02 2008 Alexey Gladkov <legion@altlinux.ru> 3.12-alt1.20080229
- New cvs snapshot (3.12).

* Sun Feb 03 2008 Alexey Gladkov <legion@altlinux.ru> 3.12-alt1.20080202
- New cvs snapshot (3.12).

* Wed Nov 28 2007 Alexey Gladkov <legion@altlinux.ru> 3.12-alt1.20071128
- New version (3.12 beta).
- Build with system sqlite and zlib.

* Tue Oct 30 2007 Alexey Gladkov <legion@altlinux.ru> 3.11.7-alt1
- New version (3.11.7).

* Fri Feb 23 2007 Alexey Gladkov <legion@altlinux.ru> 3.11.4-alt1
- New version (3.11.4).
- Build without NSS_ECC_MORE_THAN_SUITE_B.
- Update ALT root CA.

* Thu Nov 16 2006 Alexey Gladkov <legion@altlinux.ru> 3.11.3-alt1
- new version (3.11.3).
- large spec cleanup.
- build with new nspr-4.6.3.

* Sun Jul 16 2006 Alexey Gladkov <legion@altlinux.ru> 3.11.2-alt1
- new version.

* Sun Dec 25 2005 Alexey Gladkov <legion@altlinux.ru> 3.11-alt1
- new version.
- nss.pc was added.
- nss-config fixed.
- x86_64 flags fix.

* Fri Dec 02 2005 Alexey Gladkov <legion@altlinux.ru> 3.10-alt1.1
- NMU.
- nss-config bugfix.
- crmf builtin inside libnss (patch #1).
- New package: nss-utils, libnss-devel-static .

* Wed Nov 23 2005 Eugene Ostapets <eostapets@altlinux.ru> 3.10-alt1
- initial build for ALT Linux.
