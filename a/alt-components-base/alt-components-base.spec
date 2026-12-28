%define _unpackaged_files_terminate_build 1

Name: alt-components-base
Version: 0.10.19
Release: alt1

Summary: Base set of ALT Distributions components
License: GPLv2+
Group: System/Configuration/Other
URL: https://altlinux.space/alterator/alt-components-base

BuildArch: noarch

Source0: %name-%version.tar

BuildRequires: cmark
BuildRequires: autoconf-common
BuildRequires: alterator-entry >= 0.4.18
BuildRequires: python3-module-html5lib
BuildRequires(pre): rpm-macros-alterator

Provides: alterator-components-base = 0.1.5
Obsoletes: alterator-components-base < 0.2.0

%description
%summary.

%package -n alt-editions-common
Summary: Common information package for editions
Group: System/Configuration/Other

Requires: libshell

%description -n alt-editions-common
%summary.

%package -n alt-editions-server
Summary: Editions of BaseALT distribution ALT Server
Group: System/Configuration/Other

Requires: alt-components-base = %version-%release
Requires: alt-editions-common

%description -n alt-editions-server
%summary.

%package -n alt-editions-education
Summary: Editions of BaseALT distribution ALT Education
Group: System/Configuration/Other

Requires: alt-components-base = %version-%release
Requires: alt-components-vendors = %version-%release
Requires: alt-editions-common

%description -n alt-editions-education
%summary.

%package -n alt-components-vendors
Summary: Vendors set of ALT Distributions components
Group: System/Configuration/Other

Requires: alt-components-base = %version-%release

%description -n alt-components-vendors
%summary.

%prep
%setup

%build
for d in components/*/ vendors/*/*/ categories/* ; do
    find "$d" -type f -name "description*.md" -print0 | while IFS= read -r -d '' file; do
        cmark "$file" > "${file/%%md/html}"
    done
done

cd editions
autoconf
./configure

%install
# install Components
mkdir -p "%buildroot%_alterator_datadir/components/categories"

rm -f install.base_components.list install.vendors_components.list vendors_categories.list
touch install.base_components.list install.vendors_components.list vendors_categories.list

for d in categories/*/ ; do
    d="$(basename "$d")"
    f="categories/$d/$d.category"
    c="$(alterator-entry get "$f" category ||:)"

    mkdir -p "%buildroot%_alterator_datadir/components/categories/$d"
    install -v -p -m 644 -D "$f" "%buildroot%_alterator_datadir/components/categories/$d/"

    find "categories/$d" -type f \( -name "description*.html" -o -name "*.md" \) -print0 | while IFS= read -r -d '' file; do
        install -v -p -m 644 -D "$file" "%buildroot%_alterator_datadir/components/categories/$d"
    done

    if [ "$c" != "vendors" ]; then
        echo "%_alterator_datadir/components/categories/$d" >>install.base_components.list
    else
        echo "%_alterator_datadir/components/categories/$d" >>install.vendors_components.list
        echo "$(alterator-entry get "$f" name)" >>vendors_categories.list
    fi

    # Also add the 'vendors' category to the category list
    echo "vendors" >>vendors_categories.list
done

for d in components/*/ vendors/*/*/ ; do
    dd="$(dirname "$d")"
    d="$(basename "$d")"
    f="$dd/$d/$d.component"
    c="$(alterator-entry get "$f" category)"

    mkdir -p "%buildroot%_alterator_datadir/components/$d"
    install -v -p -m 644 -D "$f" "%buildroot%_alterator_datadir/components/$d"

    find "$dd/$d" -name '*.png' -type f | while read -r file; do
        install -v -p -m 664 -D "$file" "%buildroot%_alterator_datadir/components/$d"
    done

    find "$dd/$d" -type f \( -name "description*.html" -o -name "*.md" \) -print0 | while IFS= read -r -d '' file; do
        install -v -p -m 644 -D "$file" "%buildroot%_alterator_datadir/components/$d"
    done

    if grep -q "^$c$" vendors_categories.list; then
        echo "%_alterator_datadir/components/$d" >>install.vendors_components.list
    else
        echo "%_alterator_datadir/components/$d" >>install.base_components.list
    fi
done

# install Editions
mkdir -p "%buildroot%_alterator_datadir/editions"

for d in editions/edition_*/ ; do
    find "$d" -type f -name "description*.md" -print0 | while IFS= read -r -d '' file; do
        cmark "$file" > "${file/%%md/html}"
    done
done

for edition_dir in editions/edition_*/; do
    edition="$(basename "$edition_dir")"

    mkdir -p "%buildroot%_alterator_datadir/editions/$edition"

    install -v -p -m 644 -D "$edition_dir/$edition.edition" "%buildroot%_alterator_datadir/editions/$edition"

    find "$edition_dir" -type f -name "*.html" -print0 | while IFS= read -r -d '' file; do
        install -v -p -m 644 -D "$file" "%buildroot%_alterator_datadir/editions/$edition"
    done
done

install -v -p -m 755 -D scripts/alt-components-base-editions.sh %buildroot%_libexecdir/alt-components-base-editions.sh

%check
# check Components and Editions
./scripts/validate_categories.py
./scripts/validate_html.py

%triggerpostun -- alt-editions-server < 0.10.4-alt1, alt-editions-education < 0.10.4-alt1
./usr/lib/alt-components-base-editions.sh

%files -f install.base_components.list
%dir %_alterator_datadir/components
%dir %_alterator_datadir/components/categories

%files -n alt-components-vendors -f install.vendors_components.list

%files -n alt-editions-common
%_libexecdir/alt-components-base-editions.sh

%files -n alt-editions-server
%dir %_alterator_datadir/editions
%_alterator_datadir/editions/edition_server
%_alterator_datadir/editions/edition_domain
%_alterator_datadir/editions/edition_domain_ipa

%files -n alt-editions-education
%dir %_alterator_datadir/editions
%_alterator_datadir/editions/edition_education

%changelog
* Mon Dec 28 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.19-alt1
- Exclude components and packages unavailable on e2k (thx Dmitriy Terekhin).

* Thu Dec 24 2026 Evgenii Sozonov <arzdez@altlinux.org> 0.10.18-alt1
- components: Switch nextcloud-container to the ALT Registry image

* Mon Dec 14 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.17-alt1
- Add sources list for editions.
- Add udev Group Policy support (thx Valentin Sokolov).

* Fri Nov 20 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.16-alt1
- Add the Nextcloud container service component (thx Evgenii Sozonov).

* Tue Nov 17 2026 Andrey Limachko <liannnix@altlinux.org> 0.10.15-alt1
- Update categories:
  + add message brokers and search analytics categories
- Update components:
  + move kafka and rabbitmq to message brokers
  + move opensearch to search analytics
- Update editions:
  + add ALT Server 11.1.1 and ALT Domain 11.1.1 release notes
  + update license version
  + add OpenSearch 3.6 (x86_64 only) to ALT Server 11.1.1 release notes
  + update Samba to 4.22 in ALT Server and ALT Domain 11.1.1 release notes
  + update systemd, Keycloak, Squid, Docker and Chromium in ALT Server 11.1.1
    release notes
  + update systemd, Keycloak and Chromium in ALT Domain 11.1.1 release notes
  + move Kafka, RabbitMQ and OpenSearch to a separate category in ALT Server
    11.1.1 release notes
  + group kafka, rabbitmq and opensearch by new categories in edition_server

* Mon Nov 09 2026 Andrey Limachko <liannnix@altlinux.org> 0.10.14-alt1
- Update components:
  + switch zabbix-server frontend to PHP 8.5
  + switch icingaweb2 to PHP 8.5
- Update editions:
  + remove icingaweb2 from edition_domain

* Tue Oct 06 2026 Andrey Limachko <liannnix@altlinux.org> 0.10.13-alt1
- Update components:
  + add opensearch
- Update editions:
  + add opensearch to edition_server

* Tue Sep 29 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.12-alt1
- Update components:
  + add redis, valkey, kafka, rabbitmq (thx Andrey Limachko).
- Update editions:
  + add redis, valkey, kafka, rabbitmq to edition_server (thx Andrey Limachko).

* Tue Sep 29 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.10.11-alt1
* Wed Sep 23 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.10-alt1
- Add ALT Domain IPA edition (thx Danila Skachedubov).
- Update components:
  + add freeipa-server-gpo and freeipa-healthcheck
    (thx Danila Skachedubov);
  + update browsing provider metadata (thx Evgenii Sozonov);
  + drop application providers from alt-server-gnome-environment;
  + drop kernel-modules-virtualbox-addition (thx Dmitriy Terekhin).
- Update edition release and final notes (thx Danila Skachedubov).

* Mon Aug 24 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.9-alt1
- components: Add provides metadata for Alterator entries.

* Mon Jul 13 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.10.8-alt1
- editions: Drop license reference from edition_education.

* Sun Jul 12 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.10.7-alt1
- editions: Up edition_education license version 11.1 -> 11.2.

* Thu Jul 09 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.10.6-alt1
- editions: Drop education-uav from edition_education.

* Fri Jun 05 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.10.5-alt1
- Add components:
  + ca-certificates-espd and education-uav.
  + LibreOffice Xfce gtk3 variant.
- Update components:
  + normalize libreoffice-still and describe it for Windows users.
  + replace arduino with arduino-ide in education-robotics.
- Consolidate third-party repository components (netpolice, r7-office,
  rutoken) under vendors/ and validate them from the vendors/ directory.
- Update edition_education:
  + refresh it with the current component set and drop the base section.
  + substitute @YEAR@ in its final-notes.

* Fri Apr 24 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.4-alt1
- Fix:
  + package errors in the alt-server-gnome-environment component:
    remove alterator-pkg and remove architecture restrictions for
    branding-alt-server-indexhtml (thx Dmitriy Terekhin)
  + components for loongarch64 support (thx Dmitriy Terekhin and Ivan A. Melnikov)
- Add:
  + kernel-modules-yt6801 component (thx Dmitriy Terekhin)
  + variant field to edition_domain, edition_server, edition_education editions
    (thx Ajrat Makhmutov)
  + VARIANT update in /etc/os-release when updating legacy editions
    (update script moved to alt-editions-common package)

* Wed Mar 25 2026 Evgeny Sinelnikov <sin@altlinux.org> 0.10.3-alt1
- components: remove beesu legacy package from alt-server-gnome-environment
- editions,components: remove alt-csp-cryptopro component at all
- Fix documentation for alt-server (thx Dmitriy Terekhin):
  + Add documentation to alt-server-gnome-environment.
  + Don't mention edition in alt-server-gnome-environment component name.

* Mon Mar 02 2026 Evgeny Sinelnikov <sin@altlinux.org> 0.10.2-alt1
- Update components:
  + update bacula components to version 15
  + update postgresql components to PostgreSQL 18
  + remove postgresql16 component
  + add freeradius component
- Update edition_server and edition_domain
  + update server and domain release notes for 11.1
  + add keycloak and freeradius components to domain edition
  + add freeradius component to server edition
  + update postgresql to version 18 in server edition
- categories: move the "Alterator (legacy)" category up one level -
  to the "apps" category (thx Maria Alexeeva)
- docs: add guidelines for categories (thx Maria Alexeeva)

* Tue Feb 17 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.10.1-alt1
- Update edition_server and edition_domain (thx Dmitriy Terekhin):
  + add etcnet to base sections
  + move kernel-modules-drm to base sections
  + add kernel-modules-r8125 to base sections
- Update components (thx Dmitriy Terekhin):
  + add installer-feature-online-repo to alt-server-temporary-for-installer
  + replace gnome-tweaks with tuner-tweaks
  + add ptyxis and gnome-console-keybind to alt-server-gnome-environment
  + rename legacy alterator packages
  + add kernel-modules-r8125 component
  + fix typo in alt-server-temporary-for-installer component
  + remove mdns support and outdated settings

* Fri Feb 06 2026 Evgeny Sinelnikov <sin@altlinux.org> 0.10.0-alt1
- Update editions:
  + add ldap-auth-client-sssd to the main section of the server edition
  + add components to the base section of the server and domain editions:
    nfs-utils, cifs-utils, screen, arj, network-configuration, network-utils,
    ntfs-3g, btrfs-progs, jfsutils
  + move documentation components from the base to the main section in server
    and domain editions
  + add a features section to server and domain editions
  + update Kubernetes to 1.35 in the server edition
- Update components:
  + add new components: ldap-auth-client-sssd, alt-domain-ad-client-support,
    alt-server-gnome-environment, alt-server-temporary-for-installer (hidden),
    alt-server-virt-env, kubernetes1_34, kubernetes1_35, network-configuration,
    network-utils, f2fs-tools, ntfs-3g, cifs-utils and nfs-utils.
  + add iputils, traceroute, bind-utils and netlist packages to
    network-diag-tools component
  + add lftp package to network-utils component
  + add pam-limits-desktop package to alt-server-defaults component
  + add color-prompt-and-man package to base-special component
  + add gpart, ncdu and parted, hdparm, sdparm and nvme packages to storage-base
    component
  + add hwclock and eject packages to hardware-tools component
  + add su package to base-utils component
  + add os-prober package to boot-utils component
  + add dhcpcd package to etcnet component
  + add ntpdate package to ntp-utils component
  + add alterator-gpupdate legacy package to samba-ad-client-support component
  + add product-features and alt-server-features categories
  + update descriptions for etcnet, qemu-guest-agent, jfsutils and btrfs-progs
    components

* Mon Feb 02 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.9.13-alt1
- components: update doc version

* Thu Jan 29 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.9.12-alt1
- editions: update description

* Tue Jan 20 2026 Maria Alexeeva <alxvmr@altlinux.org> 0.9.11-alt1
- editions: remove the ALT Server version in edition_domain

* Sat Jan 17 2026 Evgeny Sinelnikov <sin@altlinux.org> 0.9.10-alt1
- Add initial Markdown files for component descriptions.
- Fix editions:
  + update release notes for ALT Server 11.1 and ALT Domain 11.1
  + remove and replace base-browser to chromium at server and domain editions
  + add bind component to server editions
  + remove other network components in domain edition
  + remove domain network components in server edition
  + update kubernetes to 1.33 in server and domain editions
  + update final-notes for domain add caption Documentation
    to QR codes add variable to indicate the current year in the
    copyright for the Russian-language installation fix the location
    of the elements in the final-notes file (thx Maria Fokanova)
- Fix components:
  + add kubernetes1_32 and kubernetes1_33
  + add samba-extension-laps-v2-schema package to samba-dc component
  + add bind component

* Tue Dec 30 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.9.9-alt1
- editions/education: up license version 11.0 -> 11.1

* Sat Dec 27 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.9.8-alt1
- components/education-robotics: set arch x86_64 for gz-sim

* Tue Dec 23 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.9.7-alt1
- components: change zabbix-server (thx Elena Mishina and Dmitriy Terekhin)
- editions: fix the location of the elements in the final-notes
  file closes #19 (thx Maria Fokanova)
- editions: update final-notes for server add caption 'Documentation'
  to QR codes add variable to indicate the current year in the
  copyright for the Russian-language installation (thx Maria Fokanova)

* Sat Dec 20 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.9.6-alt1
- Remove yandex from education edition.

* Mon Dec 08 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.9.5-alt1
- editions: replace freeipa-server to main section from base (conflicts with
  samba-dc) in edition_domain.
- components: add dialog to base-utils component.
- fix(check): verify category names are unique (thx Maria Alexeeva)

* Sun Oct 19 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.9.4-alt1
- components: remove alt-domain-server from education-server-apps

* Wed Oct 15 2025 Ajrat Makhmutov <rauty@altlinux.org> 0.9.3-alt1
- Remove fonts-ttf-ms from education edition.
- Fix the changelog for the 0.9.2-alt1.

* Mon Oct 13 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.9.2-alt1
- Fix edition_domain: add alterator-service-samba-ad component
- Fix components (thx Maria Alexeeva):
  + new alterator-service-samba-ad component
  + add the alt-services package to the alterator-explorer component
  + update packages names in alterator-explorer component
- Fix docs: change .section to .edition (thx Maria Alexeeva)

* Tue Sep 30 2025 Maria Alexeeva <alxvmr@altlinux.org> 0.9.1-alt1
- editions: update final-notes for edition_domain, edition_server,
  edition_education (thx Maria Fokanova)
- components: fix typo in displayname of docs category (thx Kirill Sharov)

* Mon Sep 22 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.9.0-alt1
- editions: add edition_education for ALT Education product

* Tue Sep 16 2025 Maria Alexeeva <alxvmr@altlinux.org> 0.8.4-alt1
- components: add alt-domain-docs
- components: update links to official "Basealt LLC" documentation
  (thx Olga Kamaeva)
- editions: replace alt-server-docs with alt-domain-docs
  in edition_domain

* Tue Aug 19 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.8.3-alt1
- feat: update editions validation with vendors components not included
- components: replace vendors to separate packages
- components: add pptpd component (thx Andrey Limachko)
- editions: remove alterator-legacy-kiosk from server
- editions: add pptpd to main section (thx Andrey Limachko)

* Wed Aug 13 2025 Kirill Sharov <sheriffkorov@altlinux.org> 0.8.2-alt1
- editions: change behaviour and appearance of links in final-notes
  (thx Maria Fokanova)

* Tue Aug 12 2025 Kirill Sharov <sheriffkorov@altlinux.org> 0.8.1-alt1
- editions: up license version 11.0 -> 11.1

* Mon Aug 11 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.8.0-alt1
- feat: add support editions to validation script
- add conntrack-tools, haproxy and keepalived to main section in
  edition_server (closes: 55510)
- Fix components:
  + add x2goserver component
  + add conntrack-tools component
  + add keepalived component
  + add haproxy component
  + revert glibc meta package in glibc component (closes: 55498)

* Fri Aug 08 2025 Kirill Sharov <sheriffkorov@altlinux.org> 0.7.16-alt1
- editions(release-notes): fix Proxmox VE Backup Server version
  (thx Maria Fokanova)
- build: add year configuring for edition notes

* Thu Jul 31 2025 Maria Alexeeva <alxvmr@altlinux.org> 0.7.15-alt1
- components: expand metapackages for education components

* Mon Jul 28 2025 Kirill Sharov <sheriffkorov@altlinux.org> 0.7.14-alt1
- editions: put notes for edition_domain & edition_server
- editions: fix display name of main section in edition_domain

* Tue Jul 08 2025 Maria Alexeeva <alxvmr@altlinux.org> 0.7.13-alt1
- components: update descriptions
- categories: fix display name (windows-env, infra)

* Mon May 26 2025 Michael Chernigin <chernigin@altlinux.org> 0.7.12-alt1
- components: add directory for each category to support descriptions
- components: remove component descriptions headings

* Wed May 21 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.11-alt1
- editions: revert alt-server-docs to base section

* Wed May 21 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.10-alt1
- editions: replace lsb-core to main section

* Wed May 21 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.9-alt1
- Fix components:
  + extend hw packages in hardware-tools
  + fix diffutils package name in dev-utils
- Fix editions:
  + fix system/utils packages list
  + replace io-utils to main section
  + replace hardware-tools to main section
  + add lsb to main section
  + replace fwupd to main section

* Tue May 20 2025 Andrey Cherepanov <cas@altlinux.org> 0.7.8-alt1
- components: add comments for yandex and fonts-ttf-ms

* Fri May 16 2025 Andrey Cherepanov <cas@altlinux.org> 0.7.7-alt1
- components: add localized comments for education components

* Fri May 16 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.6-alt1
- editions: add alterator-legacy-ulogd and zabbix-agent2 to main section
- Fix components:
  + add zabbix-agent2 component
  + add alterator-legacy-ulogd component
  + add admx-thunderbird package to admx-templates component

* Thu May 15 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.5-alt1
- Fix components:
  + replace branding-alt-server-{alterator,indexhtml}
    from branding-alt-server to separate component
  + replace patch and xml-utils from base-utils to separate component
  + replace fwupd from firmware-tools to separate component
  + fix kernel-modules-virtualbox package name in virtualbox component
- Fix editions:
  + replace alt-server-docs, pax, gnupg2, avahi-mdns components to main
    section for server and domain editions
  + add fwupd, branding-alt-server-common and dev-utils to main section

* Wed May 14 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.4-alt1
- editions: add gnome-boxes to server (main section)

* Wed May 14 2025 Andrey Cherepanov <cas@altlinux.org> 0.7.3-alt1
- components: add mediawiki, moodle and education-robotics

* Wed May 14 2025 Andrey Cherepanov <cas@altlinux.org> 0.7.2-alt1
- components: add fonts-ttf-ms
- components/yandex: fix name

* Tue May 06 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.1-alt1
- components: replace alterator-legacy-vsftpd to
  alterator-legacy-services category

* Mon May 05 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.7.0-alt1
- Fix components:
  + add userpasswd-gnome package to gnome-base component
  + add alterator-legacy-vsftpd component
- Fix editions:
  + add genisoimage to server main section for testing
  + add alterator-legacy-vsftpd to server
  + remove podsec from server and domain

* Thu Apr 24 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.9-alt1
- editions: replace postfix-server from main to base section
- components: remove by comment xdg and menu packages from
  base-special component
- components: remove by comment scanssh package from
  network-diag-tools component
- components: fixing typos (thx Alena Belaya) (closes: #53967)

* Mon Apr 21 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.8-alt1
- components: fix alterator-legacy-web (set alterator-net-eth)

* Sat Apr 19 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.7-alt1
- Fix editions:
  + change alterator-legacy-shares category to alterator-legacy-services
  + apply splited alterator-legacy-network-services
  + remove alterator-legacy-base component
- Fix components:
  + split alterator-legacy-network-services component for separate services
  + fix displayname and category of alterator-browser component
  + add alterator-net-eth package to alterator-legacy-lan component
  + split alterator-legacy-lan to ethernet, wifi and bondging
  + fix alterator-legacy-control component displayname and description
  + remove alterator-legacy-base component
  + replace alterator-legacy module to specific categories
  + add base alterator legacy modules to alterator-legacy-web
  + create new alterator-legacy components from alterator-legacy-base

* Fri Apr 18 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.6-alt1
- components: remove alterator-application-license package from
  alterator-explorer component.
- editions: corrected description for server and domain (thx Olga Kamaeva).

* Thu Apr 17 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.5-alt1
- editions: update descriptions for server and domain.

* Wed Apr 16 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.4-alt1
- Add samba-ad-client-support to base and main sections of alt-domain and
  alt-server editions respectively.

* Sat Apr 12 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.3-alt1
- components: remove mingetty package from base component
- Fix editions:
  + replace kernel-modules-r8168 from base to main section
  + replace systemd-timesyncd with chrony in base section
  + replace cgroup from main to base section
  + replace reiserfsprogs from main to base section

* Thu Apr 10 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.2-alt1
- Fix editions:
  + replace lsb component with lsb-core
  + replace ntp-utils from base to main section
  + replace network-manager from base to main section
- Fix components:
  + add lsb-core component
  + remove cpufreq-simple package from hardware-tools component
  + remove glibc meta package from glibc component
  + remove pam0_console from pam component
  + added new organizations to vendors (thx Anna Ivanova)

* Tue Apr 01 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.1-alt1
- Set system browser as component in server editions
- Add system browser component for products on different architectures

* Sat Mar 29 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.6.0-alt1
- Replace all vendors components and categories to separate
  alt-components-vendors subpackage

* Sat Mar 29 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.5.5-alt1
- components: adjust desktop option for alterator-legacy-kiosk,
  gtkhash and libreoffice{-still}
- components: add new vendors with compatible components (thx Anna Ivanova)
- components: add telegram_desktop to the desktop-apps category (thx Anna Ivanova)

* Wed Mar 26 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.5.4-alt1
- Remove jitsi-meet and nextcloud components from server edition

* Wed Mar 26 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.5.3-alt1
- Add proxmox-backup-server and urbackup-server components to server
  edition and urbackup-client component to server and domain editions

* Tue Mar 25 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.5.2-alt1
- Change apt-conf-branch-gostcrypto to apt-conf-branch in apt component
- Replace alterator-legacy to main section from base
- Add fonts-source component to main section for gnome-console

* Wed Mar 19 2025 Andrey Limachko <liannnix@altlinux.org> 0.5.1-alt1
- Add glibc package to glibc component
- Add inxi component to base section in server edition

* Wed Mar 19 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.5-alt1
- Merge alt-editions-server-0.4.1-alt1 package as subpackage
- Adjust display names, descriptions, etc for various components
- Move alterator-legacy-* components to alterator-legacy category
- Add brasero component and cd-dvd-apps category
- Add genisoimage, gnome-boxes, lshw and inxi components

* Tue Mar 18 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.4.1-alt1
- Replace altmediawriter and isomaster to separate category
  bootable-media-tools
- Set vendors categories and components as drafts
- Add openssh-askpass-common to ssh-client component
- Replace ssh-server component to internal services category
- Replace outdated firmware to separate component firmware-legacy
- Add iscan-firmware component for Epson flatbed scanners

* Fri Mar 14 2025 Andrey Limachko <liannnix@altlinux.org> 0.4-alt1
- feat: the pacemaker component has been added to the cluster
  category (thx Sergey Savelev)
- feat: new subdirectories with organizations have been added to the
  Vendors directory:
  + IT BASTION.
  + Gazinformservice.
  + Doctor Web.
  + ABP2B.
  Components by product names have been added to the listed
  organizations as well as to the 1C subdirectory (thx Anna Ivanova)
- feat: in the Vendors directory, subdirectories have been
  created for each vendor, with the name of the organization (without
  its legal form). For each product, components with a description
  are added to the subdirectories (thx Anna Ivanova)

* Tue Mar 11 2025 Andrey Limachko <liannnix@altlinux.org> 0.3.4-alt1
- fix: add aarch64 excludes for packages that are not in the
  aarch64 repository

* Sat Mar 08 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.3.3-alt1
- fix: rename obsolete systeminfo-license-viewer to
  alterator-application-license
- feat: add componentctl helper script for check, copy and move

* Fri Mar 07 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.3.2-alt1
- Fixed errors in some components (thx Sergey Savelev).

* Fri Mar 07 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.3.1-alt1
- Replace all -infra categories into common infra category.

* Fri Mar 07 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.3.0-alt1
- Complete refactoring: all in one for all products.

* Fri Feb 21 2025 Michael Chernigin <chernigin@altlinux.org> 0.2.7-alt2
- Add simple category validation script.
- Fix errors detected by validate_categories.py.
  + Rename edication.category into education.category.
  + Remove nonexistent category downloading from initialization.category.

* Wed Feb 19 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.2.7-alt1
- The "downloading" category has been renamed to "boot", unnecessary
  packages have been removed (thx Sergey Savelev)

* Mon Feb 17 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.2.6-alt1
- Added categories for file system, disk utilities, archiving, and
  libraries (thx Sergey Savelev)

* Wed Feb 12 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.2.5-alt1
- The category System/graphics subsystem/fonts with fonts
  has been added (thx Anna Fomina)
- The Nginx category has been added (thx Sergey Savelev)

* Fri Feb 07 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.2.4-alt1
- Added a category for package management, vendors, and terminal
  (thx Sergey Savelev)

* Fri Feb 07 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.2.3-alt1
- Subcategories of desktop environments have been moved to the graphics
  category (thx Sergey Savelyev)
- The components with printing services, avahi, core modules, xdg and
  cryptography are divided into several parts (thx Sergey Savelev)

* Mon Feb 03 2025 Michael Chernigin <chernigin@altlinux.org> 0.2.2-alt2
- Remove backends from requires (alterator-backend-component and
  alterator-backend-component_categories).

* Fri Jan 31 2025 Michael Chernigin <chernigin@altlinux.org> 0.2.2-alt1
- Remove all backend files in favour of autogenerated ones.
- Add %check section to validate all components and categories.

* Fri Jan 31 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.2.1-alt1
- Added category for Alt SP (thx Sergey Savelev)
- Added subcategory for fonts (thx Anna Fomina)
- Added category for alterator modules (thx Sergey Savelev)

* Fri Jan 31 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.2.0-alt1
- Rename to alt-components-base (this is common part of alt descriptions).

* Tue Jan 21 2025 Dmitriy Voropaev <voropaevdmtr@altlinux.org> 0.1.5-alt1
- Added components of the gnome environment (thx Sergey Savelev)

* Tue Dec 24 2024 Michael Chernigin <chernigin@altlinux.org> 0.1.4-alt1
- Add stdout_strings to components status method to get list of installed
  packages.

* Mon Dec 23 2024 Michael Chernigin <chernigin@altlinux.org> 0.1.3-alt1
- Added sections for categories (thx Sergey Savelev)
- Added nested categories (thx Sergey Savelev)

* Tue Dec 17 2024 Michael Chernigin <chernigin@altlinux.org> 0.1.2-alt1
- New components including some related to kde (thx Sergey Savelev, Elena
  Dyatlenko, Anna)
- Move categories into own dir

* Mon Nov 04 2024 Michael Chernigin <chernigin@altlinux.org> 0.1.1-alt1
- A basic set of components for ALT Server.

* Thu Oct 17 2024 Michael Chernigin <chernigin@altlinux.org> 0.1.0-alt1
- Initial build with example components.
