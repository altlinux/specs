Name: bifrost
Version: 2.9.2
Release: alt1
Summary: AI gateway with virtual keys and provider governance

# Embedded Geist fonts: OFL-1.1; go-version, chromem-go and a part of
# filepath-securejoin: MPL-2.0.
License: Apache-2.0 AND MPL-2.0 AND OFL-1.1
Group: Networking/WWW
URL: https://github.com/maximhq/bifrost
# Source-url: https://github.com/maximhq/bifrost/archive/refs/tags/transports/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.service
Source3: %name.sysusers.conf
Source4: %name.json
Source5: README.ALT.md
Source6: README.ALT.ru.md

# The UI build does not fit into the memory limit of 32-bit Node.js.
ExcludeArch: %ix86

# Refresh UI dependencies within the semver ranges allowed by upstream.
Patch: bifrost-ui-dependencies.patch

BuildRequires: golang npm gcc libsqlite3-devel /proc
BuildRequires: rolldown >= 1.5.1
BuildRequires: node-lightningcss >= 1.33.0
BuildRequires: node-tailwindcss-oxide >= 4.3.5-alt2

%description
Bifrost provides an OpenAI-compatible HTTP API for multiple AI providers,
with virtual keys, budgets and an embedded management interface.

%prep
%setup -a1
%patch -p1

%build
export GOWORK=off GOPROXY=off GOTOOLCHAIN=local GOFLAGS="-p=2"
mv vendor transports/vendor
mv node_modules ui/node_modules
# Replace nested copies too: Tailwind carries its own lightningcss.
find ui/node_modules -type d \( -path '*/node_modules/rolldown' -o \
    -path '*/node_modules/lightningcss' -o \
    -path '*/node_modules/@tailwindcss/oxide' \) -prune -exec sh -c '
    for module do
        case "$module" in
            */@tailwindcss/oxide) system_module=@tailwindcss/oxide ;;
            *) system_module=${module##*/} ;;
        esac
        rm -rf "$module"
        ln -s "/usr/lib/node_modules/$system_module" "$module"
    done
' sh {} +
cd ui
npm run build
cd ../transports
CGO_ENABLED=1 go build -mod=vendor -trimpath -tags libsqlite3 -ldflags '-X main.Version=v%version' -o bifrost ./bifrost-http

%check
export GOWORK=off GOPROXY=off GOTOOLCHAIN=local GOFLAGS="-p=2"
cd transports
go test -mod=vendor -tags libsqlite3 ./bifrost-http/handlers -run "^TestRejectStdioMCPClientIfAuthBypassed_"

%install
install -D -m755 transports/bifrost %buildroot%_bindir/bifrost
install -D -m644 %SOURCE2 %buildroot%_unitdir/bifrost.service
install -D -m644 %SOURCE3 %buildroot%_sysusersdir/bifrost.conf
install -D -m640 %SOURCE4 %buildroot%_sysconfdir/bifrost/config.json
cp %SOURCE5 %SOURCE6 .
mkdir -p %buildroot/var/lib/bifrost
ln -s /etc/bifrost/config.json %buildroot/var/lib/bifrost/config.json

%pre
%sysusers_create_package bifrost %SOURCE3

%post
%post_service bifrost

%preun
%preun_service bifrost

%files
%doc LICENSE THIRD_PARTY_NOTICES.md README.md README.ALT.md README.ALT.ru.md
%_bindir/bifrost
%_unitdir/bifrost.service
%_sysusersdir/bifrost.conf
%attr(0750,root,bifrost) %dir %_sysconfdir/bifrost
%attr(0640,root,bifrost) %config(noreplace) %_sysconfdir/bifrost/config.json
%attr(0700,bifrost,bifrost) %dir /var/lib/bifrost
/var/lib/bifrost/config.json

%changelog
* Thu Dec 24 2026 Vitaly Lipatov <lav@altlinux.ru> 2.9.2-alt1
- initial build for Sisyphus.
