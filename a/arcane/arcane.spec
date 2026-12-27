%global _unpackaged_files_terminate_build 1
%def_with check

%global import_path getarcane.dev/arcane/v3
%global commit_hash ef5eaf74fad7ee7a2524b402c89209082bdb8536
%global build_time 2026-12-24T19:31:03Z

Name: arcane
Version: 3.5.0
Release: alt1
Summary: Modern Docker and Podman management web interface
License: BSD-3-Clause
Group: System/Servers
URL: https://getarcane.app
VCS: https://github.com/getarcaneapp/arcane

Source: %name-%version.tar
Source1: vendor.tar
Source2: node_modules.tar
Source3: node_modules-frontend.tar
Source4: arcane.service
Source5: arcane.sysconfig
Source6: arcane.sysusers
Source7: arcane-agent.service
Source8: arcane-agent.sysconfig
Source9: arcane-agent.sysusers

Patch: alt-disable-cli-self-update.patch
Patch1: inlang-local-plugins.patch

ExclusiveArch: x86_64 aarch64

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: node26

%package cli
Summary: Command-line client for Arcane
Group: System/Servers

%description cli
Command-line interface for managing Arcane instances.

%package agent
Summary: Remote agent for Arcane
Group: System/Servers

%description agent
Agent daemon connecting a Docker or Podman host to a central Arcane manager.

%description
Arcane is a modern web-based management interface for Docker and Podman
containers, images, networks, volumes and Compose projects.

%prep
%setup -a1 -a2 -a3
%autopatch -p1

%build
export PATH="$PWD/node_modules/.bin:%_prefix/lib/node26/bin:$PATH"
export NODE_VERSION="$(node --version)"
export SVELTEKIT_VERSION="v$(node -p "require('./node_modules/@sveltejs/kit/package.json').version")"
export BUILD_PATH=dist
export NODE_OPTIONS="--max-old-space-size=4096"
export CI=true

node node_modules/vite-plus/bin/vp -C frontend build
mkdir -p backend/frontend/dist
cp -a frontend/dist/. backend/frontend/dist/

export GOPATH="$PWD/.gopath"
export GOCACHE="$PWD/.gocache"
export GOPROXY=off
export GOTOOLCHAIN=local
export GOWORK="$PWD/go.work"
export GOFLAGS="-mod=vendor"
export CGO_ENABLED=0

go build -buildvcs=false \
    -ldflags "-X getarcane.dev/arcane/v3/internal/config.Version=%version \
              -X getarcane.dev/arcane/v3/internal/config.Revision=%commit_hash \
              -X getarcane.dev/arcane/v3/internal/config.BuildTime=%build_time \
              -X getarcane.dev/arcane/v3/internal/config.NodeVersion=${NODE_VERSION} \
              -X getarcane.dev/arcane/v3/internal/config.SvelteKitVersion=${SVELTEKIT_VERSION}" \
    -o arcane ./backend/cmd

go build -buildvcs=false \
    -ldflags "-X getarcane.dev/cli/v3/internal/config.Version=%version \
              -X getarcane.dev/cli/v3/internal/config.Revision=%commit_hash" \
    -o arcane-cli ./cli

go build -buildvcs=false -tags exclude_frontend \
    -ldflags "-X getarcane.dev/arcane/v3/internal/config.Version=%version \
              -X getarcane.dev/arcane/v3/internal/config.Revision=%commit_hash \
              -X getarcane.dev/arcane/v3/internal/config.BuildTime=%build_time" \
    -o arcane-agent ./backend/cmd

%install
install -Dm 0755 arcane %buildroot%_bindir/%name
install -Dm 0755 arcane-cli %buildroot%_bindir/arcane-cli
install -Dm 0755 arcane-agent %buildroot%_bindir/arcane-agent
install -Dm 0644 %SOURCE4 %buildroot%_unitdir/%name.service
install -Dm 0600 %SOURCE5 %buildroot%_sysconfdir/sysconfig/%name
install -Dm 0644 %SOURCE6 %buildroot%_sysusersdir/%name.conf
install -Dm 0644 %SOURCE7 %buildroot%_unitdir/arcane-agent.service
install -Dm 0600 %SOURCE8 %buildroot%_sysconfdir/sysconfig/arcane-agent
install -Dm 0644 %SOURCE9 %buildroot%_sysusersdir/arcane-agent.conf
mkdir -p %buildroot%_sharedstatedir/%name/projects \
         %buildroot%_sharedstatedir/%name/templates \
         %buildroot%_sharedstatedir/%name/builds \
         %buildroot%_sharedstatedir/arcane-agent/projects \
         %buildroot%_sharedstatedir/arcane-agent/templates \
         %buildroot%_sharedstatedir/arcane-agent/builds

%check
export GOPATH="$PWD/.gopath"
export GOCACHE="$PWD/.gocache"
export GOPROXY=off
export GOTOOLCHAIN=local
export GOWORK="$PWD/go.work"
export GOFLAGS="-mod=vendor"
export CGO_ENABLED=0
%gotest -run '^TestSelfUpdateDisabled$' ./cli/pkg

./arcane-cli --help > arcane-cli.help
! grep -Eq '(^|[[:space:],])self-update([[:space:],]|$)' arcane-cli.help

set +e
cli_output=$(http_proxy=http://127.0.0.1:1 https_proxy=http://127.0.0.1:1 \
             HTTP_PROXY=http://127.0.0.1:1 HTTPS_PROXY=http://127.0.0.1:1 \
             NO_PROXY= no_proxy= \
             ./arcane-cli self-update 2>&1)
cli_rc=$?
set -e
printf '%%s\n' "$cli_output"
test "$cli_rc" -eq 1
printf '%%s\n' "$cli_output" | grep -F 'unknown command "self-update"'

%pre
%sysusers_create_package %name %SOURCE6

%post
%post_service %name

%preun
%preun_service %name

%files
%_bindir/%name
%_unitdir/%name.service
%_sysusersdir/%name.conf
%config(noreplace) %_sysconfdir/sysconfig/%name
%dir %attr(0750, _%name, _%name) %_sharedstatedir/%name
%dir %attr(0750, _%name, _%name) %_sharedstatedir/%name/projects
%dir %attr(0750, _%name, _%name) %_sharedstatedir/%name/templates
%dir %attr(0750, _%name, _%name) %_sharedstatedir/%name/builds

%files cli
%_bindir/arcane-cli

%pre agent
%sysusers_create_package arcane-agent %SOURCE9

%post agent
%post_service arcane-agent

%preun agent
%preun_service arcane-agent

%files agent
%_bindir/arcane-agent
%_unitdir/arcane-agent.service
%_sysusersdir/arcane-agent.conf
%config(noreplace) %_sysconfdir/sysconfig/arcane-agent
%dir %attr(0750, _arcane-agent, _arcane-agent) %_sharedstatedir/arcane-agent
%dir %attr(0750, _arcane-agent, _arcane-agent) %_sharedstatedir/arcane-agent/projects
%dir %attr(0750, _arcane-agent, _arcane-agent) %_sharedstatedir/arcane-agent/templates
%dir %attr(0750, _arcane-agent, _arcane-agent) %_sharedstatedir/arcane-agent/builds

%changelog
* Sun Dec 27 2026 Alexander Makeenkov <amakeenk@altlinux.org> 3.5.0-alt1
- Initial build for ALT.
