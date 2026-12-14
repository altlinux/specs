%global import_path sigs.k8s.io/cluster-api
%global _unpackaged_files_terminate_build 1

%global bname cluster-api-manager

%global gitCommit 3b76fe197df61fa9dcefe42044ecd2073d0b388b

%global gitMajor 1

%global gitMinor 10

%global gitVersion v1.10.1-2-g3b76fe197

%global gitReleaseCommit 647a1b741bc86dd759583a44b50a3ba8dbd326c4

Name:    cozystack-cluster-api
Version: 1.10.1
Release: alt1

Summary: Kubernetes Cluster API
License: Apache-2.0
Group:   System/Configuration/Other
Url:     https://cluster-api.sigs.k8s.io
Vcs:     https://github.com/kubernetes-sigs/cluster-api

Source0: %name-%version.tar
Source1: vendor.tar
Source2: go.mod

Patch0: %name-%version-fix-duration-overflow-32bit.patch
Patch1: %name-%version-fix-cel-cost-overflow-32bit.patch
Patch2: %name-%version-fix-go-vet-non-constant-format.patch

ExclusiveArch: %go_arches

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: golang >= 1.26
BuildRequires: /proc

%description
Cluster API provides declarative APIs and tooling to simplify
provisioning, upgrading, and operating multiple Kubernetes clusters.

%package kubeadm-bootstrap
Summary: Kubeadm Bootstrap Provider for Cluster API
Group:   System/Configuration/Other

%description kubeadm-bootstrap
Kubeadm Bootstrap Provider implements the bootstrap provider
for Kubernetes Cluster API using kubeadm.

%package kubeadm-control-plane
Summary: Kubeadm Control Plane Provider for Cluster API
Group:   System/Configuration/Other

%description kubeadm-control-plane
Kubeadm Control Plane Provider implements the control plane
provider for Kubernetes Cluster API using kubeadm.

%package -n clusterctl
Summary: CLI for Kubernetes Cluster API
Group:   System/Configuration/Other

%description -n clusterctl
clusterctl is a command-line tool for managing Kubernetes
Cluster API providers and clusters.

%prep
%setup -a 1

cp -f %SOURCE2 go.mod

%patch0 -p1
%patch1 -p1
%patch2 -p1

%build
export BUILDDIR="$PWD/.gopath"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export GOFLAGS="-trimpath -mod=vendor"

DATE_FMT="+%%Y-%%m-%%dT%%H:%%M:%%SZ"
BUILD_DATE=$(date -u -d "@$SOURCE_DATE_EPOCH" "$DATE_FMT" 2>/dev/null || \
            date -u -r "$SOURCE_DATE_EPOCH" "$DATE_FMT" 2>/dev/null || \
            date -u "$DATE_FMT")

LDFLAGS="-X %import_path/version.gitVersion=%gitVersion \
         -X %import_path/version.gitMajor=%gitMajor \
         -X %import_path/version.gitMinor=%gitMinor \
         -X %import_path/version.gitTreeState=clean \
         -X %import_path/version.gitCommit=%gitCommit \
         -X %import_path/version.gitReleaseCommit=%gitReleaseCommit \
         -X %import_path/version.buildDate=$BUILD_DATE"

%golang_prepare

pushd $BUILDDIR/src/%import_path

%gobuild -o %bname .
%gobuild -o kubeadm-bootstrap-manager ./bootstrap/kubeadm
%gobuild -o kubeadm-control-plane-manager ./controlplane/kubeadm
%gobuild -o clusterctl ./cmd/clusterctl

%install
export BUILDDIR="$PWD/.gopath"

install -Dm755 $BUILDDIR/src/%import_path/%bname \
    %buildroot%_bindir/%bname
install -Dm755 $BUILDDIR/src/%import_path/kubeadm-bootstrap-manager \
    %buildroot%_bindir/kubeadm-bootstrap-manager
install -Dm755 $BUILDDIR/src/%import_path/kubeadm-control-plane-manager \
    %buildroot%_bindir/kubeadm-control-plane-manager
install -Dm755 $BUILDDIR/src/%import_path/clusterctl \
    %buildroot%_bindir/clusterctl

%check
# Cluster API integration tests require envtest (kube-apiserver and etcd),
# which are unavailable in the offline Hasher environment.
# CAPI_DISABLE_TEST_ENV disables envtest startup; packages requiring it
# are excluded below, while tests in the remaining packages are executed.
export BUILDDIR="$PWD/.gopath"
export GOFLAGS="-trimpath -mod=vendor"
export GOPATH="$BUILDDIR:%go_path"
export CAPI_DISABLE_TEST_ENV=1

pushd "$BUILDDIR/src/%import_path"

# Go packages whose tests require envtest.
SKIP_PACKAGES=$(cat <<'EOF'
bootstrap/kubeadm/internal/controllers
controllers/clustercache
controllers/crdmigrator
controllers/remote
controlplane/kubeadm/internal
controlplane/kubeadm/internal/controllers
exp/internal/controllers
exp/runtime/internal/controllers
internal/controllers/cluster
internal/controllers/clusterclass
internal/controllers/clusterresourceset
internal/controllers/machine
internal/controllers/machinedeployment
internal/controllers/machinehealthcheck
internal/controllers/machineset
internal/controllers/topology/cluster
internal/controllers/topology/cluster/structuredmerge
internal/util/ssa
internal/webhooks/test
util/patch
EOF
)

PACKAGES=$(go list ./... | while IFS= read -r pkg; do
    relative=${pkg#%import_path/}

    if ! printf '%s\n' "$SKIP_PACKAGES" | grep -Fxq "$relative"; then
        printf '%s\n' "$pkg"
    fi
done)

if [ -z "$PACKAGES" ]; then
    echo "ERROR: no test packages selected"
    exit 1
fi

echo "Packages selected for testing:"
printf '%s\n' "$PACKAGES"

%gotest $PACKAGES

%files
%_bindir/%bname
%doc README.md

%files kubeadm-bootstrap
%_bindir/kubeadm-bootstrap-manager

%files kubeadm-control-plane
%_bindir/kubeadm-control-plane-manager

%files -n clusterctl
%_bindir/clusterctl

%changelog
* Tue Dec 01 2026 Aleksandr Gamzin <gamzin@altlinux.org> 1.10.1-alt1
- Initial build for sisyphus.
