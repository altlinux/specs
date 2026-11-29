# Keep the executable root shared with GitLab CE (ALT defaults to /usr/lib).
%global _libexecdir /usr/libexec

%global import_path gitlab.com/gitlab-org/gitlab-shell/v14

Name:    gitlab-shell
Version: 14.42.0
Release: alt1

Summary: GitLab Shell handles git SSH sessions for GitLab

License: MIT
Group:   Networking/Other
Url:     https://gitlab.com/gitlab-org/gitlab-shell

# Source-url: https://gitlab.com/gitlab-org/gitlab-shell/-/archive/v%version/gitlab-shell-v%version.tar.gz
Source:  %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.config.yml
Source3: %name.sysusers
Source4: %name.tmpfiles
Source5: gitlab-sshd.service
Source6: %name.sshd.conf.example
Source7: README.ALT
Source8: %name-secret

ExclusiveArch: x86_64

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.23.0

%description
GitLab Shell handles git SSH sessions for GitLab and modifies
the list of authorized keys. GitLab Shell is not a Unix shell
nor a replacement for Bash or Zsh.

GitLab Shell also provides gitlab-sshd, an alternative SSH server
for GitLab that does not use the system's OpenSSH.

%prep
%setup -a1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export GOFLAGS="-mod=vendor"
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
export GO_TAGS="tracer_static tracer_static_jaeger continuous_profiler_stackdriver"

%golang_prepare

cd .build/src/%import_path
mkdir -p bin
go build -ldflags "-X main.Version=v%version -X main.BuildTime=19700101.000000" \
    -tags "$GO_TAGS" -o bin/ ./cmd/...

%install
install -pm644 %SOURCE6 %SOURCE7 .
cd .build/src/%import_path
install -d %buildroot%_libexecdir/%name/bin %buildroot%_bindir
for binary in bin/gitlab-*; do
    install -pm755 "$binary" %buildroot%_libexecdir/%name/bin/
    ln -s %_libexecdir/%name/"$binary" %buildroot%_bindir/
done
install -pm644 VERSION %buildroot%_libexecdir/%name/VERSION
ln -s %_sysconfdir/%name/config.yml %buildroot%_libexecdir/%name/config.yml
ln -s %_sysconfdir/%name/.gitlab_shell_secret %buildroot%_libexecdir/%name/.gitlab_shell_secret
install -Dpm644 %SOURCE2 %buildroot%_sysconfdir/%name/config.yml
install -Dpm644 %SOURCE3 %buildroot%_sysusersdir/%name.conf
install -Dpm644 %SOURCE4 %buildroot%_tmpfilesdir/%name.conf
install -Dpm644 %SOURCE5 %buildroot%_unitdir/gitlab-sshd.service
install -Dpm755 %SOURCE8 %buildroot%_libexecdir/%name/%name-secret
# Only metadata is packaged for the secret; service startup creates its contents.
touch %buildroot%_sysconfdir/%name/.gitlab_shell_secret

%pre
%sysusers_create_package %name %SOURCE3

%post
%tmpfiles_create %name.conf

%preun
%preun_service gitlab-sshd

%check
cd .build/src/%import_path
export GOPATH="$PWD/../../..:%go_path"
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
bin/gitlab-shell -version | grep -F 'v%version'
go test -mod=vendor ./internal/...

%files
%doc README.md LICENSE README.ALT %name.sshd.conf.example
%_bindir/gitlab-shell
%_bindir/gitlab-sshd
%_bindir/gitlab-shell-check
%_bindir/gitlab-shell-authorized-keys-check
%_bindir/gitlab-shell-authorized-principals-check
%_libexecdir/%name/
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/config.yml
%ghost %config(noreplace,missingok) %attr(0640,root,git) %_sysconfdir/%name/.gitlab_shell_secret
%_sysusersdir/%name.conf
%_tmpfilesdir/%name.conf
%_unitdir/gitlab-sshd.service

%changelog
* Fri Mar 13 2026 Vitaly Lipatov <lav@altlinux.ru> 14.42.0-alt1
- initial build for ALT Sisyphus

