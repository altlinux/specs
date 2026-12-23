%define cargo_prep %nil
%define cargo_build %rust_build
%define cargo_install %rust_install

Name: matrix-authentication-service
Version: 1.31.1
Release: alt1

Summary: OAuth 2.0 and OpenID Connect authentication server for Matrix

License: AGPL-3.0-only
Group: Networking/Other
URL: https://github.com/element-hq/matrix-authentication-service
# Source-url: https://github.com/element-hq/matrix-authentication-service.git
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: mas.service
Source3: mas.sysusers
Source4: mas-share.tar.gz

ExclusiveArch: x86_64 aarch64

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc
BuildRequires: rpm-build-cmake gcc-c++ opa
Requires: ca-certificates

%description
Matrix Authentication Service (MAS) is an OAuth 2.0 and OpenID Connect
provider designed for use with Matrix homeservers such as Synapse.

It provides user authentication, session management, and upstream
identity provider integration for the Matrix ecosystem.

Requires PostgreSQL >= 13 as a database backend with the pg_trgm extension
(postgresqlNN-contrib on the database server; on PostgreSQL < 16 run
CREATE EXTENSION pg_trgm as a superuser before upgrading).

%prep
%setup -a1

# Patch default paths from /usr/local/share to /usr/share
sed -i 's|/usr/local/share/mas-cli|/usr/share/mas-cli|g' \
    crates/config/src/sections/templates.rs \
    crates/config/src/sections/policy.rs \
    crates/config/src/sections/http.rs

# Reduce memory usage during linking: disable LTO and use more codegen units
sed -i '/^\[profile.release\]/,/^$/{
    s/^codegen-units = 1/codegen-units = 16/
    s/^lto = true/lto = false/
    s/^lto = "thin"/lto = false/
}' Cargo.toml

%cargo_prep

cat <<EOF >> .cargo/config.toml

[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
%make_build -C policies policy.wasm
export VERGEN_GIT_DESCRIBE="v%version"
%cargo_build --bin mas-cli --no-default-features --features docker

%install
install -Dm0755 target/release/mas-cli %buildroot%_bindir/mas-cli
install -Dm0644 %SOURCE2 %buildroot%_unitdir/mas.service
install -Dm0644 %SOURCE3 %buildroot%_sysusersdir/mas.conf

# Use the policy built from the same sources as mas-cli.
mkdir -p %buildroot%_datadir/mas-cli
tar xzf %SOURCE4 -C %buildroot%_datadir/mas-cli/ --strip-components=1 --exclude=share/policy.wasm
install -m0644 policies/policy.wasm %buildroot%_datadir/mas-cli/

# Config directory
mkdir -p %buildroot%_sysconfdir/mas

%pre
%sysusers_create_inline u _mas - "Matrix Authentication Service" /nonexistent /usr/sbin/nologin

%files
%doc README.md LICENSE
%_bindir/mas-cli
%_unitdir/mas.service
%_sysusersdir/mas.conf
%dir %_sysconfdir/mas
%_datadir/mas-cli/

%changelog
* Wed Dec 23 2026 Vitaly Lipatov <lav@altlinux.ru> 1.31.1-alt1
- new version 1.31.1
- fixes:
  + GHSA-8ww5-r5jp-fv6r: fix XSS in client registration redirect URIs.
  + GHSA-fvp4-5fmc-7qx7: fix CSRF in the GraphQL API.
- added BuildRequires: opa to build the WebAssembly policy from source.

* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 1.31.0-alt1
- new version 1.31.0

* Thu Nov 26 2026 Vitaly Lipatov <lav@altlinux.ru> 1.30.0-alt1
- new version 1.30.0

* Wed Nov 11 2026 Vitaly Lipatov <lav@altlinux.ru> 1.29.0-alt1
- new version 1.29.0
- fixes:
  + CVE-2026-111943: fix trust in compromised eMudhra intermediates.
- update wasmtime to 50.0.1 for a type-check fix.
- skip unused frontend dependency installation.

* Thu Oct 29 2026 Vitaly Lipatov <lav@altlinux.ru> 1.28.0-alt1
- new version 1.28.0

* Sun Oct 11 2026 Vitaly Lipatov <lav@altlinux.ru> 1.26.0-alt1
- new version 1.26.0
- security fixes:
  + RUSTSEC-2026-0285, GHSA-2mjx-qc3c-rqvc: fix rustls accepting TLS 1.3 handshake messages across encryption levels
  + RUSTSEC-2026-0258, GHSA-q83h-524g-xf6h: fix h2 unbounded empty DATA frames
  + RUSTSEC-2026-0204: fix crossbeam-epoch invalid pointer dereference
- update share data (templates, translations, assets, policy) to 1.26.0
- use rpm-build-cmake instead of cmake in BuildRequires
- disable thin LTO in the release profile to reduce memory usage

* Fri Apr 03 2026 Vitaly Lipatov <lav@altlinux.ru> 1.14.0-alt1
- initial build for ALT Sisyphus
- added ca-certificates requirement
- fixed default HTTP assets path
