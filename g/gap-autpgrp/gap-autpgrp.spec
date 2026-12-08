%define repo autpgrp

Name: gap-autpgrp
Summary: GAP: Computing the Automorphism Group of a p-Group
License: GPL-2.0-or-later
Group: Sciences/Mathematics
Version: 1.13.1
Release: alt1
Url: https://gap-packages.github.io/autpgrp/
VCS: https://github.com/gap-packages/autpgrp

# Source-url: https://github.com/gap-packages/autpgrp/releases/download/v%version/autpgrp-%version.tar.gz
Source: autpgrp-%version.tar
Patch: autpgrp-%version-%release.patch

BuildPreReq: rpm-macros-gap

BuildArch: noarch
Requires: gap >= 4.12

%description
The AutPGrp package introduces a new function to compute the
automorphism group of a finite $p$-group. The underlying algorithm is
a refinement of the methods described in O'Brien (1995). In
particular, this implementation is more efficient in both time and
space requirements and hence has a wider range of applications than
the ANUPQ method.

%prep
%setup -n autpgrp
%patch -p1

%build
%install
%gappkg_simple_install

%files -f %name.files
%gap_sitelib/%repo/

%changelog
* Tue Dec 08 2026 Leontiy Volodin <lvol@altlinux.org> 1.13.1-alt1
- New version 1.13.1.

* Thu Sep 24 2026 Leontiy Volodin <lvol@altlinux.org> 1.13.0-alt1
- New version 1.13.0.

* Tue Jun 02 2026 Leontiy Volodin <lvol@altlinux.org> 1.12.0-alt1
- New version 1.12.0.

* Tue Sep 30 2025 Leontiy Volodin <lvol@altlinux.org> 1.11.1-alt2
- Moved files from autpgrp-version to autpgrp.

* Fri Sep 26 2025 Leontiy Volodin <lvol@altlinux.org> 1.11.1-alt1
- New version 1.11.1.
- Added VCS tag.

* Mon Aug 08 2022 Leontiy Volodin <lvol@altlinux.org> 1.11-alt1
- 1.11.

* Tue May 17 2022 Leontiy Volodin <lvol@altlinux.org> 1.10.2-alt1
- 1.10.2.
- Changed url tag.

* Fri Jun 11 2021 Leontiy Volodin <lvol@altlinux.org> 1.10-alt1
- Initial build for ALT Sisyphus (thanks opensuse for the spec).
