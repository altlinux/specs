Name:    watchexec
Version: 2.10.0
Release: alt1

Summary: Executes commands in response to file modifications
License: Apache-2.0
Group:   Other
Url:     https://github.com/watchexec/watchexec

Packager: Mikhail Gordeev <obirvalger@altlinux.org>

Source:   %name-%version.tar

BuildRequires(pre): rpm-build-rust
BuildRequires: /proc /dev/pts

ExcludeArch: %ix86

%description
Software development often involves running the same commands over and over.
Boring!

watchexec is a simple, standalone tool that watches a path and runs a command
whenever it detects modifications.

%prep
%setup
mkdir -p .cargo
cat > .cargo/config <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
%rust_build

%install
%rust_install
install -Dm 644 completions/zsh %buildroot/%_datadir/zsh/site-functions/_%name
install -Dm 644 doc/%name.1 %buildroot/%_man1dir/%name.1

%check
%rust_test

%files
%_bindir/%name
%_man1dir/%name.1.*
%_datadir/zsh/site-functions/_%name
%doc *.md

%changelog
* Mon Dec 28 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.10.0-alt1
- new version 2.10.0

* Wed Dec 16 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.9.1-alt1
- new version 2.9.1

* Wed Dec 09 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.9.0-alt1
- new version 2.9.0

* Fri Oct 23 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.8.0-alt1
- new version 2.8.0

* Fri Sep 18 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.7.3-alt1
- new version 2.7.3

* Fri Sep 11 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.7.2-alt1
- new version 2.7.2

* Thu Sep 03 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.7.1-alt1
- new version 2.7.1

* Mon Aug 24 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.6.1-alt1
- new version 2.6.1

* Thu Apr 23 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.5.1-alt1
- new version 2.5.1

* Wed Mar 04 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.5.0-alt1
- new version 2.5.0

* Wed Feb 25 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.4.3-alt1
- new version 2.4.3

* Wed Jan 21 2026 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.3-alt1
- new version 2.3.3

* Mon May 19 2025 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.2-alt1
- new version 2.3.2

* Mon Mar 17 2025 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.0-alt1
- new version 2.3.0

* Mon Dec 16 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.2.1-alt1
- new version 2.2.1

* Fri Oct 25 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.2.0-alt1
- new version 2.2.0

* Wed Sep 18 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.1.2-alt1
- new version 2.1.2

* Mon May 15 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.22.3-alt1
- new version 1.22.3

* Mon Mar 27 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.22.2-alt1
- new version 1.22.2

* Wed Mar 15 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.21.1-alt1
- new version 1.21.1

* Thu Jan 19 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.21.0-alt1
- new version 1.21.0

* Sun Nov 06 2022 Mikhail Gordeev <obirvalger@altlinux.org> 1.20.6-alt1
- new version 1.20.6

* Sun Sep 12 2021 Mikhail Gordeev <obirvalger@altlinux.org> 1.17.1-alt1
- Initial build for Sisyphus
