%global import_path gitlab.com/gitlab-org/cluster-integration/gitlab-agent/v18

Name: gitlab-kas
Version: 18.0.6
Release: alt1

Summary: GitLab Agent Server for Kubernetes

License: MIT
Group: Networking/Other
Url: https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent

# Version pinned by GitLab v18.0.6 GITLAB_KAS_VERSION.
# Source-url: https://gitlab.com/gitlab-org/cluster-integration/gitlab-agent/-/archive/v%version/gitlab-agent-v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.service
Source3: config.yaml
Source4: %name.sysusers
Source5: README.ALT.md
Source6: README.ALT.ru.md
Source7: setup-secrets

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.23.4

%description
GitLab Agent Server (KAS) connects Kubernetes agents to a self-managed
GitLab instance. This package contains only the server, not the agentk
client deployed in Kubernetes. Its version matches GitLab CE 18.0.6.

%prep
%setup -a1

%build
export GOFLAGS=-mod=vendor
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local

go build -trimpath -ldflags "-X %import_path/cmd.Version=v%version -X %import_path/cmd.GitRef=v%version" -o kas ./cmd/kas

%install
install -Dpm755 kas %buildroot%_bindir/kas
install -Dpm644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dpm644 %SOURCE3 %buildroot%_sysconfdir/gitlab/kas/config.yaml
install -Dpm644 %SOURCE4 %buildroot%_sysusersdir/%name.conf
install -Dpm755 %SOURCE7 %buildroot%_libexecdir/%name/setup-secrets
touch %buildroot%_sysconfdir/gitlab/kas/.private_api_secret
touch %buildroot%_sysconfdir/gitlab/kas/.websocket_token_secret
cp %SOURCE5 %SOURCE6 .

%pre
%sysusers_create_package %name %SOURCE4

%post
%post_systemd_postponed %name

%preun
%preun_systemd %name

%check
export GOFLAGS=-mod=vendor
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
go test -count=1 -timeout=120s ./pkg/kascfg ./internal/tool/ioz ./internal/tool/cryptoz
./kas --version | grep -F '%version'

%files
%doc README.md LICENSE README.ALT.md README.ALT.ru.md
%_bindir/kas
%_libexecdir/%name/
%_unitdir/%name.service
%_sysusersdir/%name.conf
%dir %attr(0750,root,git) %_sysconfdir/gitlab
%dir %attr(0750,root,git) %_sysconfdir/gitlab/kas
%config(noreplace) %attr(0640,root,git) %_sysconfdir/gitlab/kas/config.yaml
%ghost %config(noreplace,missingok) %attr(0640,root,git) %_sysconfdir/gitlab/kas/.private_api_secret
%ghost %config(noreplace,missingok) %attr(0640,root,git) %_sysconfdir/gitlab/kas/.websocket_token_secret

%changelog
* Fri Dec 11 2026 Vitaly Lipatov <lav@altlinux.ru> 18.0.6-alt1
- initial build for ALT Sisyphus (GitLab CE 18.0.6).

