# The Go binary is stripped at link time (-s -w): it carries no DWARF, so
# find-debuginfo has nothing to extract and eu-strip would only rewrite the
# file; keep both off it.
%global __strip /bin/true

Name: cloudflared
Version: 2026.12.2
Release: alt1

Summary: Client for Cloudflare Tunnel
License: Apache-2.0
Group: Networking/Other

Url: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/
Vcs: https://github.com/cloudflare/cloudflared
Packager: Nazarov Denis <nenderus@altlinux.org>

# https://github.com/cloudflare/cloudflared/archive/%version/%name-%version.tar.gz
Source0: %name-%version.tar
# go mod vendor
Source1: vendor.tar

BuildRequires: golang >= 1.27.5

# See the %%__strip comment at the top: also silences the brp "stripped ELF"
# warning and keeps the binary out of the debuginfo package.
%add_debuginfo_skiplist %_bindir/%name

# The date of the upstream release tag, stamped into the version output so
# rebuilds are deterministic.
%global build_time 2026-12-17

%description
cloudflared is a command-line client and daemon for Cloudflare Tunnel
(formerly Argo Tunnel). It keeps an outbound-only connection to the
Cloudflare edge network, so local services can be exposed through it
without opening ports on the machine, and remote clients can reach it.
Applications use it for remote access, e.g. the T3 Code desktop app
(the `t3 up` command).

The build marks itself as installed by a package manager: the
`cloudflared update` command and the automatic updater are disabled and
point at the package manager instead, updates arrive with the package.

%prep
%setup -a 1

%build
export GOTOOLCHAIN=local
go build -o %name -trimpath -v \
    -ldflags "-s -w -buildid= \
        -X main.Version=%version \
        -X main.BuildTime=%build_time \
        -X github.com/cloudflare/%name/cmd/%name/updater.BuiltForPackageManager=ALT" \
    ./cmd/%name
sed -e "s/\${VERSION}/%version/g" -e "s/\${DATE}/%build_time/g" \
    cloudflared_man_template > %name.1
gzip -9f %name.1

%check
./%name --version
./%name --version | grep -F "%version"
# The package-manager marker must disable both the update command and the
# automatic updater without reaching the network.
./%name update 2>&1 | grep -F "installed by ALT"

%install
%__install -Dp -m0755 %name %buildroot%_bindir/%name
%__install -Dp -m0644 %name.1.gz %buildroot%_mandir/man1/%name.1.gz

%files
%doc README.md CHANGES.md LICENSE
%_bindir/%name
%_mandir/man1/%name.1.*

%changelog
* Thu Dec 31 2026 Nazarov Denis <nenderus@altlinux.org> 2026.12.2-alt1
- Initial build
