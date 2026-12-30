Name:    flyline
Version: 1.12.0
Release: alt1

Summary: A Bash plugin that provides a modern line editing interface
License: GPL-3.0-only
Group:   Shells
URL:     https://github.com/HalFrgrd/flyline
VCS:     https://github.com/HalFrgrd/flyline

Source: %name-%version.tar
Source1: %name-development-%version.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
Requires: bash
Requires: bubblewrap

%description
Flyline: a Bash plugin to replace readline for a modern line editing
experience: syntax highlighting, agent integration, rich prompts,
tooltips, fuzzy history search, and more!

To activate flyline in the current shell, run:
    enable -f %_libdir/%name/libflyline.so flyline

To enable it permanently, add these lines to your ~/.bashrc:
    if [[ $- == *i* ]]; then
        enable -f %_libdir/%name/libflyline.so flyline
    fi

%prep
%setup -a1
%rust_prep
# Replace git dependency sources with vendored copies (offline build)
cat >> .cargo/config.toml <<'EOF'

[source."git+https://github.com/HalFrgrd/ansi-to-tui.git?branch=main"]
git = "https://github.com/HalFrgrd/ansi-to-tui.git"
branch = "main"
replace-with = "vendored-sources"

[source."git+https://github.com/HalFrgrd/flycomp.git?rev=754be16d7a2130ad12b6d038d42a8933c92c103f"]
git = "https://github.com/HalFrgrd/flycomp.git"
rev = "754be16d7a2130ad12b6d038d42a8933c92c103f"
replace-with = "vendored-sources"

[source."git+https://github.com/HalFrgrd/ratatui.git?branch=inline_viewport_improvments"]
git = "https://github.com/HalFrgrd/ratatui.git"
branch = "inline_viewport_improvments"
replace-with = "vendored-sources"

[source."git+https://github.com/HalFrgrd/skim?rev=7908ee85a5f6cd49575925fcc0bdef3999409d26"]
git = "https://github.com/HalFrgrd/skim"
rev = "7908ee85a5f6cd49575925fcc0bdef3999409d26"
replace-with = "vendored-sources"

[source."git+https://github.com/HalFrgrd/termina.git?rev=dfa34e768a46d298e4b06fff6242c3d571f7061f"]
git = "https://github.com/HalFrgrd/termina.git"
rev = "dfa34e768a46d298e4b06fff6242c3d571f7061f"
replace-with = "vendored-sources"
EOF

%build
%rust_build

%install
# flyline is a Bash loadable builtin (cdylib), not an executable
install -Dm 644 target/release/libflyline.so %buildroot%_libdir/%name/libflyline.so

%files
%doc LICENSE-GPLv3 LICENSE-MIT README.md
%dir %_libdir/%name
%_libdir/%name/libflyline.so

%changelog
* Wed Dec 30 2026 Sergey Palcheh <minergenon@altlinux.org> 1.12.0-alt1
- new version 1.12.0

* Tue Nov 17 2026 Sergey Palcheh <minergenon@altlinux.org> 1.11.0-alt1
- new version 1.11.0

* Mon Oct 19 2026 Sergey Palcheh <minergenon@altlinux.org> 1.10.0-alt1
- new version 1.10.0

* Mon Sep 21 2026 Sergey Palcheh <minergenon@altlinux.org> 1.9.0-alt1
- new version 1.9.0

* Mon Sep 14 2026 Sergey Palcheh <minergenon@altlinux.org> 1.8.0-alt1
- new version 1.8.0

* Sat Sep 05 2026 Sergey Palcheh <minergenon@altlinux.org> 1.7.1-alt1
- Initial build for Sisyphus
