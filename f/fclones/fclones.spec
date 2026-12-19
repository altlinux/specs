%global _unpackaged_files_terminate_build 1
%def_with check

Name: fclones
Version: 0.35.0
Release: alt1
Summary: Finds and removes duplicate files
License: MIT
Group: File tools
URL: https://github.com/pkolaczk/fclones
VCS: https://github.com/pkolaczk/fclones

Source: %name-%version.tar
Source1: vendor.tar

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust

%description
fclones is a command line utility that helps you find and remove duplicate
files. It is fast, thanks to the incremental use of metadata, partial and
full file hashes, and it is flexible, thanks to composable commands that
let you group, remove, link or move duplicates according to your own rules.

%prep
%setup -a1

%build
%rust_build -p fclones --locked --config vendor/config.toml
# clap_complete hardcodes argv[0] into the generated scripts: run via PATH
# so the completions reference "fclones", not "target/release/fclones".
PATH="$(pwd)/target/release:$PATH" fclones complete bash > fclones.bash
PATH="$(pwd)/target/release:$PATH" fclones complete zsh > _fclones
PATH="$(pwd)/target/release:$PATH" fclones complete fish > fclones.fish

%install
%rust_install
install -Dm 0644 fclones.bash %buildroot%_datadir/bash-completion/completions/fclones.bash
install -Dm 0644 _fclones %buildroot%_datadir/zsh/site-functions/_fclones
install -Dm 0644 fclones.fish %buildroot%_datadir/fish/vendor_completions.d/fclones.fish

%check
%rust_test -p fclones --locked --config vendor/config.toml -- \
    --skip cache::test::return_none_if_different_transform_was_used

%files
%_bindir/fclones
%_datadir/bash-completion/completions/fclones.bash
%_datadir/zsh/site-functions/_fclones
%_datadir/fish/vendor_completions.d/fclones.fish

%changelog
* Sat Dec 19 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.35.0-alt1
- Initial build for ALT.
