Name: pve-docs
Summary: PVE Documentation
Version: 9.3.1
Release: alt1
License: AGPL-3.0+ and GFDL-1.3+
Group: Documentation
Url: https://git.proxmox.com/

Source: %name-%version.tar

ExclusiveArch: x86_64 aarch64 loongarch64
BuildArch: noarch
BuildRequires: asciidoc-a2x asciidoc source-highlight xmlto mailcap pve-common pve-doc-generator >= 9.3.1
BuildRequires: perl(MediaWiki/API.pm) perl(JSON.pm)
BuildRequires: libpve-manager-perl >= 9.3.1 pve-acme
BuildRequires: pve-container >= 6.1.29 pve-qemu-server >= 9.2.24
BuildRequires: pve-storage >= 9.1.26 pve-network >= 1.6.16 pve-access-control >= 9.2.4
BuildRequires: proxmox-widget-toolkit-dev >= 5.2.24

%description
PVE Documentation files

%prep
%setup -q -n %name-%version
grep 'proxmox.com' * -rl | while read f; do
	sed -i 's|proxmox.com|basealt.ru|' $f
done
sed -i 's|{python}|python3|' asciidoc/*.conf
rm -f pvesubscription.adoc getting-help.adoc howto-improve-pve-docs.adoc pve-package-repos.adoc pve-faq.adoc pve-installation.adoc pve-system-requirements.adoc translation.adoc pve-installation-media.adoc cpu-models.conf.adoc firmware-updates.adoc

%build
%make update-static DOCRELEASE=%version
# The ALT index links to the HTML guide. The RPM does not ship a PDF.
%make -o pve-admin-guide.pdf DOCRELEASE=%version

%install

mkdir -p %buildroot%_datadir/%name/{api-viewer,images/screenshot}
install -m644 *.html %buildroot%_datadir/%name/
install -m644 api-viewer/apidoc.js %buildroot%_datadir/%name/api-viewer/
install -m644 api-viewer/index.html %buildroot%_datadir/%name/api-viewer/
install -m644 images/*.svg %buildroot%_datadir/%name/images/
install -m644 images/screenshot/*.png %buildroot%_datadir/%name/images/screenshot/

%check
test -s %buildroot%_datadir/%name/pve-admin-guide.html
grep -Fq '/nodes/{node}/vitastor/status' %buildroot%_datadir/%name/api-viewer/apidoc.js
grep -Fq 'cli_qm_block' %buildroot%_datadir/%name/qm.1.html
grep -Fq 'altlinux' %buildroot%_datadir/%name/pct.1.html

%files
%doc debian/copyright
%_datadir/%name

%changelog
* Wed Dec 16 2026 Sergey Konev <darisishe@altlinux.org> 9.3.1-alt1
- 9.3.1.
- Skip building the PDF, which is not distributed in the RPM.
- Regenerate the API, CLI and configuration reference from the ALT packages.
- Document APT-RPM history, Ceph installation and the ALT kernel backport.
- Fix the VLAN example link and omit the unavailable subscription command.

* Wed Nov 11 2026 Alexey Shabalin <shaba@altlinux.org> 9.2.13-alt1
- 9.2.13

* Wed Jul 22 2026 Sergey Konev <darisishe@altlinux.org> 9.2.3-alt1
- 9.2.3

* Tue Jun 09 2026 Sergey Konev <darisishe@altlinux.org> 9.2.2-alt1
- 9.2.2

* Tue Jan 20 2026 Sergey Konev <darisishe@altlinux.org> 9.1.2-alt1
- 9.1.2

* Thu Sep 25 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 9.0.8-alt2
- fix: correct resource paths, drop obsolete links (ALT #56110)

* Thu Aug 14 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 9.0.8-alt1
- remove references to missing chapters (Ceph repos, ISO installer)

* Fri Jul 11 2025 Ivan A. Melnikov <iv@altlinux.org> 8.4.0-alt2
- NMU: build on loongarch64

* Mon Apr 14 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 8.4.0-alt1
- 8.4.0 

* Wed Dec 18 2024 Sergey Konev <darisishe@altlinux.org> 8.3.1-alt2
- Merged upstream changes

* Mon Dec 02 2024 Alexey Shabalin <shaba@altlinux.org> 8.3.1-alt1
- 8.3.1

* Thu Aug 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.2.3-alt1
- 8.2.3

* Fri Mar 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.5-alt1
- 8.1.5

* Wed Mar 13 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.4-alt1
- 8.1.4

* Fri Mar 01 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.3-alt1
- 8.1.3

* Thu May 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.2-alt2
- add copyright file

* Fri Mar 24 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.2-alt1
- 7.4-2

* Fri Mar 10 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.3.1-alt1
- 7.3-1

* Wed Nov 23 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.5-alt1
- 7.2-5

* Thu May 05 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.2-alt1
- 7.2-2

* Mon Mar 21 2022 Alexey Shabalin <shaba@altlinux.org> 7.1.2-alt1
- 7.1-2
- build doc generator from separated package

* Tue Jul 27 2021 Valery Inozemtsev <shrek@altlinux.ru> 7.0.5-alt1
- 7.0-5

* Thu Jun 03 2021 Valery Inozemtsev <shrek@altlinux.ru> 6.4.2-alt1
- 6.4-2

* Mon Nov 30 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.3.1-alt1
- 6.3-1

* Wed Jul 08 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.2.4-alt1
- 6.2-4

* Tue Jul 30 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.4-alt1
- 6.0-4

* Mon May 20 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.4.2-alt1
- 5.4-2

* Wed Dec 12 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.3.1-alt1
- 5.3-1

* Mon Nov 19 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.10-alt1
- 5.2-10

* Wed Jul 18 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.2.3-alt1
- 5.2-3

* Tue Dec 12 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.12-alt1
- 5.0-12

* Mon Oct 23 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.10-alt1
- 5.0-10

* Mon Sep 25 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.9-alt0.M80C.1
- backport to c8 branch

* Thu Jul 13 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.9-alt1
- 5.0-9

* Mon Dec 12 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.4.1-alt1
- 4.4-1

* Fri Dec 09 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.19-alt2
- remove pve-admin-guide.pdf

* Mon Dec 05 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.19-alt1
- 4.3-19

* Fri Dec 02 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.18-alt1
- 4.3-18

* Wed Nov 23 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.16-alt1
- 4.3-16

* Fri Oct 21 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.12-alt1
- 4.3-12

* Sun Oct 09 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.5-alt2
- pve-doc-generator: fixed build man pages

* Fri Oct 07 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.5-alt1
- 4.3-5

* Tue Oct 04 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.3.2-alt1
- 4.3-2

* Mon Sep 26 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.11-alt1
- 4.2-11

* Fri Sep 16 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.10-alt1
- 4.2-10

* Mon Aug 22 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.8-alt1
- 4.2-8

* Mon Jun 06 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2.5-alt1
- 4.2-5

* Sat May 21 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.2-alt1
- initial release

