Name: export-cybertalk
Version: 0.9.3
Release: alt1

License: AGPL-3.0-or-later
Group: Other

URL: https://altlinux.space/shad/export-cybertalk
VCS: https://altlinux.space/shad/export-cybertalk

Summary: Simple CLI utility for export Sisyphus|p1* news

BuildArch: noarch
AutoProv: nopython3

Requires: python3-module-socks

BuildRequires(pre): rpm-build-python3

Source: %name-%version.tar

%description
Simple CLI utility for export in text file or show Sisyphus|p1* news.

Supports automatic translation into Russian.

%prep
%setup

%build
%install
install -Dm755 src/%name %buildroot%_bindir/%name

%files
%_bindir/%name
%doc LICENSE *.md

%changelog
* Sun Dec 27 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.9.3-alt1
- 0.9.2 -> 0.9.3

* Sun Dec 20 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.9.2-alt1
- changed visual display of the exporting operation in silent mode
- changed visual display of the updating *.ectf
- added a notification for data receipt

* Fri Nov 27 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.9.1-alt1
- split the export into --toTG and --toMD

* Wed Nov 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.9.0-alt1
- added a mechanism to skip an update if a timeout or other error occurs with the SOCKS proxy.
- added auto-check and auto-update of packages summary from the project repository
- fixed: used local maintainer name file just when --enable-translate
- added escaping of some characters
- update to grep due to a change in the maintainers file format, intended to eliminate duplicate entries in the selection

* Wed Nov 04 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.8.2-alt1
- 0.8.1 -> 0.8.2

* Mon Nov 02 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.8.1-alt1
- 0.8.0 -> 0.8.1

* Sun Nov 01 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.8.0-alt1
- added translite module for mantainer names
- added auto-check and auto-update of maintainer names from the project repository
- fixed: output maintainer name

* Fri Oct 30 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.7.3-alt1
- 0.7.2 -> 0.7.3

* Fri Oct 23 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.7.2-alt1
- replacing an en dash with an em dash
- fixed: added a line break before displaying bugs information
- slightly changed display information about the maintainer

* Sat Oct 17 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.7.1-alt1
- added a Ctrl+C execution reset
- added visualization of exporting in silent mode

* Fri Oct 16 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.7.0-alt1
- take outed a separate line in write function
- changed export format for TG
- the default path has been changed to $HOME/tmp/
- the export file name has been changed. It now consists of the selected brunch and the current date. For example, p11-16-10-2026.md
- added the ability to use a different path. For example, it would look like this: export-cybertalk p11 --toMD --enable-translate --path=/home/shad

* Sat Oct 10 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.6.2-alt1
- 0.6.1 -> 0.6.2

* Fri Oct 09 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.6.1-alt1
- 0.5.2 -> 0.6.1

* Wed Oct 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.5.2-alt1
- 0.5.1 -> 0.5.2

* Wed Sep 16 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.5.1-alt1
- 0.5 -> 0.5.1

* Wed Aug 26 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.5-alt1
- 0.4 -> 0.5

* Fri Aug 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.4-alt1
- 0.3 -> 0.4

* Sat Jul 18 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.3-alt1
- 0.2 -> 0.3

* Tue Jul 14 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.2-alt1
- Initial build.

