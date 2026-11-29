%global import_path gitlab.com/gitlab-org/gitaly/v16

Name:    gitaly
Version: 18.0.6
Release: alt1

Summary: Git RPC service for handling all git calls made by GitLab

License: MIT
Group:   Networking/Other
Url:     https://gitlab.com/gitlab-org/gitaly

# Source-url: https://gitlab.com/gitlab-org/gitaly.git
Source:  %name-%version.tar
Source1: %name-development-%version.tar

Source2: %name.service
Source3: %name.sysusers
Source4: %name.tmpfiles
Source5: %name.config.toml

Patch0: %name-no-bundled-git.patch

ExclusiveArch: x86_64

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.23

# Gitaly runs the system git via exec.LookPath (the bundled git is removed by
# the patch), so this dependency can not be found automatically.
# Gitaly 18.0 supports git 2.47.0 and newer.
Requires: git-core >= 2.47.0

%description
Gitaly is a Git RPC service for handling all the git calls made by GitLab.

Gitaly is a gRPC server that handles git operations on behalf of GitLab,
providing high-level RPC access to Git repositories. All git operations
from GitLab (UI, API, and git push/pull) go through Gitaly.

%package -n praefect
Summary: Praefect is a router and transaction manager for Gitaly

Group: Networking/Other

%description -n praefect
Praefect is an optional reverse proxy for Gitaly to manage a cluster of
Gitaly nodes for high availability. Praefect provides transaction management,
automatic failover, and load balancing.

%prep
%setup -a1
%patch0 -p1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export GOFLAGS="-mod=vendor"
export GO_BUILD_TAGS="tracer_static,tracer_static_jaeger,tracer_static_stackdriver,continuous_profiler_stackdriver"
export GO_LDFLAGS="-X ${IMPORT_PATH}/internal/version.version=%version"

%golang_prepare

cd .build/src/%import_path

# Build packed executables first (embedded into gitaly binary)
mkdir -p _build/bin
for cmd in gitaly-hooks gitaly-ssh gitaly-lfs-smudge gitaly-gpg; do
    go build -o "_build/bin/$cmd" \
        -ldflags "-B gobuildid ${GO_LDFLAGS}" \
        ./cmd/$cmd
done

# Build installed executables
for cmd in gitaly praefect gitaly-backup gitaly-blackbox gitaly-debug gitaly-wrapper; do
    if [ "$cmd" = "gitaly" ] || [ "$cmd" = "praefect" ]; then
        go build -o "_build/bin/$cmd" \
            -ldflags "-B gobuildid ${GO_LDFLAGS}" \
            -tags "${GO_BUILD_TAGS}" \
            ./cmd/$cmd
    else
        go build -o "_build/bin/$cmd" \
            -ldflags "-B gobuildid ${GO_LDFLAGS}" \
            ./cmd/$cmd
    fi
done

%install
cd .build/src/%import_path
install -Dpm755 _build/bin/gitaly %buildroot%_bindir/gitaly
install -Dpm755 _build/bin/gitaly-backup %buildroot%_bindir/gitaly-backup
install -Dpm755 _build/bin/gitaly-blackbox %buildroot%_bindir/gitaly-blackbox
install -Dpm755 _build/bin/gitaly-debug %buildroot%_bindir/gitaly-debug
install -Dpm755 _build/bin/gitaly-wrapper %buildroot%_bindir/gitaly-wrapper
install -Dpm755 _build/bin/praefect %buildroot%_bindir/praefect
install -Dpm644 %SOURCE5 %buildroot%_sysconfdir/gitaly/config.toml
install -Dpm644 %SOURCE2 %buildroot%_unitdir/gitaly.service
install -Dpm644 %SOURCE3 %buildroot%_sysusersdir/gitaly.conf
install -Dpm644 %SOURCE4 %buildroot%_tmpfilesdir/gitaly.conf

%pre
%sysusers_create_package %name %SOURCE3

%post
%tmpfiles_create gitaly.conf

%check
cd .build/src/%import_path
export GOPATH="$PWD/../../..:%go_path"
export GOFLAGS="-mod=vendor"
# the version must be embedded by the linker
_build/bin/gitaly --version | grep -F '%version'
go test ./internal/version/... ./internal/helper/text/...

%files
%doc README.md LICENSE
%_bindir/gitaly
%_bindir/gitaly-backup
%_bindir/gitaly-blackbox
%_bindir/gitaly-debug
%_bindir/gitaly-wrapper
%dir %_sysconfdir/gitaly
%config(noreplace) %_sysconfdir/gitaly/config.toml
%_unitdir/gitaly.service
%_sysusersdir/gitaly.conf
%_tmpfilesdir/gitaly.conf

%files -n praefect
%doc config.praefect.toml.example
%_bindir/praefect

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 18.0.6-alt1
- initial build for ALT Sisyphus

