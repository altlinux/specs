%define kiota_version v1.32.4

Name:    keycloak
Version: 26.8.4
Release: alt1

Summary: Open Source Identity and Access Management For Modern Applications and Services
License: Apache-2.0
Group:   System/Servers
Url:     https://github.com/keycloak/keycloak

Packager: Andrey Cherepanov <cas@altlinux.org>

ExclusiveArch: x86_64

Source: %name-%version.tar
Source1: kc.sh
Source2: m2.tar
Source3: node.tar
Source4: keycloak.service
Patch0: keycloak-alt-remove-javaPathHelper.patch
Patch1: keycloak-alt-pathes.patch
Patch2: keycloak-alt-ssl-certificates.patch
Patch3: 0001-Exclude-base-theme-from-settings.patch

BuildRequires(pre): /proc rpm-build-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
# For kiota
BuildRequires: libicu

Requires: java-21-openjdk
Requires(post): cert-sh-functions

AutoReqProv: yes, noosgi-fc

%description
Keycloak provides user federation, strong authentication, user management,
fine-grained authorization, and more.

%prep
%setup
%autopatch -p1
test -d ~/.m2 && rm -rf ~/.m2
test -d js/node_modules && rm -rf js/{node,node_modules}
tar xf %SOURCE2 -C ~

# Disable build test modules
%pom_disable_module test-framework
%pom_disable_module tests
%pom_disable_module tests authzen
%pom_disable_module tests rest/admin-v2
%pom_disable_module tests scim
%pom_disable_module tests ssf

# Unpack node modules
tar xf %SOURCE3
mkdir -p js/libs/keycloak-admin-client/.kiota/%kiota_version
cp js/kiota-binary/kiota js/libs/keycloak-admin-client/.kiota/%kiota_version

%build
export KIOTA_VERSION=%kiota_version
pushd quarkus
mvn -f ../pom.xml clean install -am -DskipTestsuite -DskipExamples -DskipTests -DskipProtoLock=true
popd

%install
mkdir -p %buildroot%_libexecdir/%name/data
tar xf quarkus/dist/target/%name-%version.tar.gz --strip=1 -C %buildroot%_libexecdir/%name
mkdir -p %buildroot%_sysconfdir
mv %buildroot%_libexecdir/%name/conf %buildroot%_sysconfdir/%name
install -Dpm 0755 %SOURCE1 %buildroot%_bindir/kc.sh
install -Dpm 0644 %SOURCE4 %buildroot%_unitdir/keycloak.service
mkdir -p %buildroot%_sharedstatedir/%name
mkdir -p %buildroot%_sysconfdir/%name/ssl/{private,certs}

%pre
getent group keycloak >/dev/null || /usr/sbin/groupadd -r keycloak
getent passwd keycloak >/dev/null || /usr/sbin/useradd -r \
  -g keycloak -d %_sharedstatedir/%name -s /bin/bash -c "Keycloak" keycloak

%preun
%preun_service keycloak

%post
# Generate SSL key
if [ ! -e /etc/keycloak/ssl/certs/keycloak.pem ]; then
  SSLDIR=%_sysconfdir/%name/ssl cert-sh generate keycloak ||:
  chown keycloak:keycloak %_sysconfdir/%name/ssl/private/keycloak.* ||:
  chmod 640 %_sysconfdir/%name/ssl/private/keycloak.* ||:
fi
# Copy template configuration
test -f /usr/share/keycloak/conf/keycloak.conf && cp -f /usr/share/keycloak/conf/keycloak.conf /etc/keycloak/keycloak.conf
# Set hostname
HOST="$(hostname -f)"
grep -q ^hostname /etc/keycloak/keycloak.conf || subst "s|^#hostname=.*|hostname=$HOST|" /etc/keycloak/keycloak.conf
# Fix path to new location of SSL key
grep -q '^https-certificate-file=/var/lib/ssl' /etc/keycloak/keycloak.conf && subst 's|^https-certificate-file=.*|https-certificate-file=/etc/keycloak/ssl/certs/keycloak.pem|' /etc/keycloak/keycloak.conf
grep -q '^https-certificate-key-file=/var/lib/ssl' /etc/keycloak/keycloak.conf && subst 's|^https-certificate-key-file=.*|https-certificate-key-file=/etc/keycloak/ssl/private/keycloak.pem|' /etc/keycloak/keycloak.conf
# Rebuild instance
/usr/bin/kc.sh build &>/dev/null ||:
chown -R keycloak:keycloak %_libexecdir/%name/data
%post_service keycloak

%files
%doc README.md
%attr(0750,keycloak,keycloak) %dir %_sysconfdir/%name
%attr(0750,keycloak,keycloak) %dir %_sysconfdir/%name/truststores
%attr(0750,keycloak,keycloak) %dir %_sysconfdir/%name/ssl
%attr(0750,keycloak,keycloak) %dir %_sysconfdir/%name/ssl/certs
%attr(0750,keycloak,keycloak) %dir %_sysconfdir/%name/ssl/private
%config(noreplace) %attr(0660,keycloak,keycloak) %_sysconfdir/%name/%name.conf
%config(noreplace) %attr(0660,keycloak,keycloak) %_sysconfdir/%name/cache-ispn.xml
%config(noreplace) %_unitdir/keycloak.service
%_bindir/kc.sh
%doc %_sysconfdir/%name/README.md
%_libexecdir/%name
%attr(0750,keycloak,keycloak) %dir %_libexecdir/%name/data
%attr(0750,keycloak,keycloak) %dir %_libexecdir/%name/lib/quarkus
%attr(0750,keycloak,keycloak) %dir %_sharedstatedir/%name

%changelog
* Mon Dec 21 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.4-alt1
- New version (fixes: CVE-2026-118425, CVE-2026-28367, CVE-2026-28368,
  CVE-2026-28369, CVE-2026-125652, CVE-2026-133221, CVE-2026-133220,
  CVE-2026-133228, CVE-2026-133224, CVE-2026-133225, CVE-2026-133537,
  CVE-2026-133536, CVE-2026-136703, CVE-2026-137602, CVE-2026-143801,
  CVE-2026-135768, CVE-2026-144906, CVE-2026-148842).

* Wed Dec 16 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.3-alt1
- New version (fixes: CVE-2026-18967, CVE-2026-97176, CVE-2026-105302,
  CVE-2026-107604, CVE-2026-109082, CVE-2026-114438, CVE-2026-116470,
  CVE-2026-116468, CVE-2026-117627, CVE-2026-117859, CVE-2026-117688,
  CVE-2026-118030, CVE-2026-118947, CVE-2026-118959, CVE-2026-119605,
  CVE-2026-119210, CVE-2026-119276, CVE-2026-119281, CVE-2026-119280,
  CVE-2026-110261, CVE-2026-110260, CVE-2026-110257, CVE-2026-110263,
  CVE-2026-110258, CVE-2026-107314, CVE-2026-107315, CVE-2026-119277,
  CVE-2026-110879, CVE-2026-118489, CVE-2026-135100, CVE-2026-133222,
  CVE-2026-127227, CVE-2026-133434, CVE-2026-133431, CVE-2026-133227,
  CVE-2026-114461, CVE-2026-112206).

* Thu Nov 05 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.2-alt1
- New version (fixes: CVE-2026-92358, CVE-2026-105305, CVE-2026-107623,
  CVE-2026-107889, CVE-2026-111497, CVE-2026-112201, CVE-2026-112208,
  CVE-2026-110932, CVE-2026-107123, CVE-2026-107124, CVE-2026-107602,
  CVE-2026-110931, CVE-2026-97367, CVE-2026-97174, CVE-2026-114232,
  CVE-2026-97847, CVE-2026-96547, CVE-2026-96457, CVE-2026-96460,
  CVE-2026-97848, CVE-2026-109081, CVE-2026-93998, CVE-2026-96453,
  CVE-2026-92857, CVE-2026-103112, CVE-2026-97175, CVE-2026-96447,
  CVE-2026-82965, CVE-2026-96448, CVE-2026-92855, CVE-2026-92856,
  CVE-2026-19688, CVE-2026-117691).

* Wed Oct 14 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.1-alt2
- Added vendoring libraries for stable branches.

* Tue Oct 13 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.1-alt1
- New version (fixes: CVE-2026-15943, CVE-2026-18569, CVE-2026-82968,
  CVE-2026-94001, CVE-2026-94000, CVE-2026-94218, CVE-2026-94215,
  CVE-2026-94213, CVE-2026-94217, CVE-2026-96446, CVE-2026-96445,
  CVE-2026-97177, CVE-2026-95503, CVE-2026-97311, CVE-2026-97846,
  CVE-2026-101333, CVE-2026-91777, CVE-2026-103884, CVE-2026-107121).

* Thu Oct 01 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.0-alt2
- Added vendoring libraries for stable branches.

* Thu Oct 01 2026 Andrey Cherepanov <cas@altlinux.org> 26.8.0-alt1
- New version (fixes: CVE-2026-12388, CVE-2026-14781, CVE-2026-19608,
  CVE-2026-54515, CVE-2026-59889, CVE-2026-59903).

* Thu Oct 01 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.5-alt1
- New version (fixes: CVE-2026-16103, CVE-2026-18206, CVE-2026-18203,
  CVE-2026-18207, CVE-2026-18208, CVE-2026-18211, CVE-2026-18217,
  CVE-2025-66021, CVE-2026-89298, CVE-2026-88770, CVE-2026-84939,
  CVE-2026-8798, CVE-2026-13505, CVE-2026-93999).

* Thu Sep 17 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.4-alt1
- New version (fixes: CVE-2026-90997, CVE-2026-79651, CVE-2026-74909,
  CVE-2026-19607, CVE-2026-17526, CVE-2026-18212).

* Wed Sep 02 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.3-alt2
- Add vendoring libraries for build to p11 and c10f2.

* Tue Sep 01 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.3-alt1
- New version (fixes: CVE-2026-35563, CVE-2026-16093, CVE-2026-16072,
  CVE-2026-16108, CVE-2026-16105, CVE-2026-16089, CVE-2026-16104,
  CVE-2026-16106, CVE-2026-17059, CVE-2026-18218, CVE-2026-18215,
  CVE-2026-18201, CVE-2026-18209, CVE-2026-18214, CVE-2026-18571,
  CVE-2026-18572, CVE-2026-18573, CVE-2026-18570, CVE-2026-19729,
  CVE-2026-79652).

* Thu Aug 20 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.2-alt1
- New version (fixes: CVE-2026-45292, CVE-2026-14613, CVE-2026-59888,
  CVE-2026-59889, CVE-2026-15945, CVE-2026-17048, CVE-2026-15571,
  CVE-2026-18963).

* Thu Aug 06 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.1-alt1
- New version (fixes: CVE-2026-9793, CVE-2026-4629, CVE-2026-14209,
  CVE-2026-14614, CVE-2026-14615).
- Disabled all test modules.
- Removed org/keycloak vendoring libraries.

* Thu Jul 09 2026 Andrey Cherepanov <cas@altlinux.org> 26.7.0-alt1
- New version (fixes: CVE-2026-9796, CVE-2026-9689, CVE-2026-9798,
  CVE-2026-11986).

* Fri Jun 26 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.4-alt1
- New version (fixes: CVE-2026-9099, CVE-2026-9083, CVE-2026-9086,
  CVE-2026-9705, CVE-2026-9795, CVE-2026-9799, CVE-2026-9800, CVE-2026-11800).

* Sat Jun 06 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.3-alt1
- New version (fixes: CVE-2026-0707, CVE-2026-4800, CVE-2026-4874,
  CVE-2026-7500, CVE-2026-8830, CVE-2026-8922, CVE-2026-9087, CVE-2026-9088,
  CVE-2026-9704, CVE-2026-9791, CVE-2026-9792, CVE-2026-9794, CVE-2026-9801,
  CVE-2026-9802, CVE-2026-37977, CVE-2026-42581).

* Sun May 31 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.2-alt2
- Built with java-21-openjdk-devel.

* Wed May 20 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.2-alt1
- New version (fixes: CVE-2026-0636, CVE-2026-3505, CVE-2026-4628,
  CVE-2026-4630, CVE-2026-5588, CVE-2026-5598, CVE-2026-6856, CVE-2026-7307,
  CVE-2026-7504, CVE-2026-7507, CVE-2026-7571, CVE-2026-33870, CVE-2026-33871,
  CVE-2026-37978, CVE-2026-37979, CVE-2026-37980, CVE-2026-37981,
  CVE-2026-37982).

* Wed May 13 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.1-alt2
- Made /usr/lib/keycloak/lib/quarkus writeable for user keycloak.

* Mon Apr 20 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.1-alt1
- New version (fixes: CVE-2026-4366, CVE-2026-4633).

* Wed Apr 08 2026 Andrey Cherepanov <cas@altlinux.org> 26.6.0-alt1
- New version.

* Fri Apr 03 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.7-alt1
- New version (fixes: CVE-2025-14083, CVE-2026-1002, CVE-2026-3429,
  CVE-2026-4634, CVE-2026-4636, CVE-2026-3872, CVE-2026-4282).

* Thu Mar 19 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.6-alt1
- New version (fixes: CVE-2026-1180, CVE-2026-1035, CVE-2025-14777,
  CVE-2025-14082, CVE-2026-3121, CVE-2026-3190, CVE-2026-3911,
  CVE-2026-2366).

* Fri Mar 06 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.5-alt1
- New version (fixes: CVE-2026-3047, CVE-2026-3009, CVE-2026-2603,
  CVE-2026-2092).
- Fix path to new location of SSL key in /etc/keycloak/keycloak.conf.

* Sun Feb 22 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.4-alt1
- New version (fixes: CVE-2026-1190, CVE-2026-0707, CVE-2025-5416,
  CVE-2026-2575, CVE-2026-2733).
- Run service under non-privileged user (ALT #57787).
- Used certificates from /etc/keycloak/ssl.

* Tue Feb 10 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.3-alt1
- New version (fixes: CVE-2026-1609, CVE-2026-1529, CVE-2026-1486,
  CVE-2025-14778).

* Mon Jan 26 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.2-alt1
- New version (fixes: CVE-2025-67735).

* Thu Jan 15 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.1-alt1
- New version.

* Wed Jan 07 2026 Andrey Cherepanov <cas@altlinux.org> 26.5.0-alt1
- New version.

* Thu Dec 11 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.7-alt3
- Required strictly java-21-openjdk.

* Thu Dec 11 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.7-alt2
- Mentioned https://github.com/advisories/GHSA-93vm-mqpw-8wh3 (fixes: CVE-2025-13467).

* Tue Dec 02 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.7-alt1
- New version.

* Wed Nov 26 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.6-alt1
- New version.

* Thu Nov 13 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.5-alt2
- Rebuilt with Java 21.x.

* Wed Nov 12 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.5-alt1
- New version.

* Sat Nov 08 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.4-alt1
- New version.

* Fri Nov 07 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.3-alt1
- New version.

* Fri Oct 24 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.2-alt1
- New version.

* Sun Oct 19 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.1-alt1
- New version.

* Wed Oct 01 2025 Andrey Cherepanov <cas@altlinux.org> 26.4.0-alt1
- New version (fixes: CVE-2025-48924, CVE-2025-7962).

* Thu Sep 25 2025 Andrey Cherepanov <cas@altlinux.org> 26.3.5-alt1
- New version (fixes: CVE-2025-58057, CVE-2025-58056).

* Sat Sep 13 2025 Andrey Cherepanov <cas@altlinux.org> 26.3.4-alt1
- New version.

* Sat Aug 23 2025 Andrey Cherepanov <cas@altlinux.org> 26.3.3-alt1
- New version.

* Fri Aug 22 2025 Andrey Cherepanov <cas@altlinux.org> 26.3.2-alt1
- New version (fixes: CVE-2025-49574, CVE-2025-7365, CVE-2025-5416).
- Excluded base theme drom settings.

* Sat May 31 2025 Andrey Cherepanov <cas@altlinux.org> 26.2.5-alt1
- New version.

* Fri May 09 2025 Andrey Cherepanov <cas@altlinux.org> 26.2.4-alt1
- New version.

* Mon May 05 2025 Andrey Cherepanov <cas@altlinux.org> 26.2.3-alt1
- New version.

* Fri May 02 2025 Andrey Cherepanov <cas@altlinux.org> 26.2.2-alt1
- New version.
- Security fixes:
  + CVE-2025-3910 Two factor authentication bypass
  + CVE-2025-3501 Keycloak hostname verification

* Fri Apr 25 2025 Andrey Cherepanov <cas@altlinux.org> 26.2.1-alt1
- New version.

* Sat Apr 12 2025 Andrey Cherepanov <cas@altlinux.org> 26.2.0-alt1
- New version.
- Security fixes:
  + CVE-2024-12397 - HTTP Request Smuggling in io.quarkus.http:quarkus-http-core dist/quarkus

* Wed Mar 19 2025 Andrey Cherepanov <cas@altlinux.org> 26.1.4-alt1
- New version.

* Sun Mar 02 2025 Andrey Cherepanov <cas@altlinux.org> 26.1.3-alt1
- New version.
- Security fixes:
  + CVE-2025-0736 Error during JGroups channel creation may reveal secure information
  + CVE-2024-47072 XStream is vulnerable to a Denial of Service attack due to stack overflow from a manipulated binary input stream

* Wed Feb 19 2025 Andrey Cherepanov <cas@altlinux.org> 26.1.2-alt2
- (%%post) Copy configuration files from /usr/share/keycloak/conf.
- Mention CVE-2024-7260, fixed in 24.0.7.

* Tue Feb 11 2025 Andrey Cherepanov <cas@altlinux.org> 26.1.2-alt1
- New version.
- Security fixes:
  + CVE-2024-11736 Unrestricted admin use of system and environment variables
  + CVE-2024-11734 Denial of Service in Keycloak Server via Security Headers
  + CVE-2024-10451 Sensitive Data Exposure in Keycloak Build Process
  + CVE-2024-10270 Potential Denial of Service
  + CVE-2024-10492 Keycloak path trasversal
  + CVE-2024-9666  Keycloak proxy header handling Denial-of-Service (DoS) vulnerability
  + CVE-2024-10039 Bypassing mTLS validation
  + CVE-2021-44549 org.eclipse.angus/angus-mail: Enabling Secure Server Identity Checks for Safer SMTPS Communication
  + CVE-2024-8883 Vulnerable Redirect URI Validation Results in Open Redirect
  + CVE-2024-8698 Improper Verification of SAML Responses Leading to Privilege Escalation in Keycloak
  + CVE-2024-7341 Session fixation in the SAML adapters

* Sun May 26 2024 Andrey Cherepanov <cas@altlinux.org> 24.0.4-alt2
- Moved config to /etc/keycloak.
- Marked config file as %%config(noreplace) (ALT #50434).
- Moved keycloak homedir to /usr/lib/keycloak.
- Added service file

* Thu May 09 2024 Andrey Cherepanov <cas@altlinux.org> 24.0.4-alt1
- New version.

* Sat Apr 27 2024 Andrey Cherepanov <cas@altlinux.org> 24.0.3-alt1
- Initial build for Sisyphus (ALT #44193).
