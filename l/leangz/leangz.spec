Name: leangz
Version: 0.1.21
Release: alt1

Summary: Lean theorem prover archive utility

License: Apache-2.0 AND MIT
Group: Development/Other
URL: https://github.com/digama0/leangz
# Source-url: https://github.com/digama0/leangz/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc
BuildRequires: rust-cargo rustc
BuildRequires: pkgconfig(libzstd)

%description
leangz builds the leangz and leantar utilities for Lean project archive
compression and decompression.

%prep
%setup -a1
install -D %SOURCE2 leangz-%version/.cargo/config.toml

%build
cd leangz-%version
export ZSTD_SYS_USE_PKG_CONFIG=1
%rust_build --bins

%install
install -D -m755 target/release/leangz %buildroot%_bindir/leangz
install -D -m755 target/release/leantar %buildroot%_bindir/leantar
install -d %buildroot%_docdir/%name-%version
for crate in ../vendor/*; do
    for notice in "$crate"/LICENSE* "$crate"/COPYING*; do
        test -f "$notice" || continue
        install -D -m644 "$notice" \
            "%buildroot%_docdir/%name-%version/$(basename "$crate")/$(basename "$notice")"
    done
done

%files
%_bindir/leangz
%_bindir/leantar
%doc %_docdir/%name-%version

%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.1.21-alt1
- new version 0.1.21

* Tue Dec 08 2026 Vitaly Lipatov <lav@altlinux.ru> 0.1.20-alt1
- initial build for Sisyphus.

