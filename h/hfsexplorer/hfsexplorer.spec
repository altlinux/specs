%define _unpackaged_files_terminate_build 1

Name: hfsexplorer
Version: 2026.4.9
Release: alt1

Summary: Java library for reading Apple HFS file systems
Group: Development/Java
License: GPL-3.0-or-later
URL: https://www.catacombae.org/hfsexplorer/
VCS: https://github.com/unsound/hfsexplorer

Source0: %name-%version.tar
# Commit fc01a5f1bb4666a987bfa622b790ba56f74c62eb pinned by HFSExplorer.
Source1: catacombaeframework-fc01a5f.tar

BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
Requires: catacombaeframework = %EVR

%description
Java classes from HFSExplorer for reading Apple partition maps and browsing
HFS, HFS Plus, and HFSX volumes. This package provides the filesystem library.

%package -n catacombaeframework
Summary: Java stream and utility classes used by HFSExplorer
Group: Development/Java
License: LGPL-2.1-or-later

%description -n catacombaeframework
The Catacombae Framework provides random-access stream adapters and
utilities used by HFSExplorer.

%prep
%setup -a 1

%build
mkdir -p framework-classes hfs-classes
framework=catacombaeframework-fc01a5f
find "$framework/src/base/java" -name '*.java' -print | LC_ALL=C sort > framework.sources
javac --release 8 -encoding UTF-8 -d framework-classes @framework.sources
jar --create --file csframework.jar -C framework-classes .
find src/java/org/catacombae/storage -name '*.java' -print | LC_ALL=C sort > hfs.sources
javac --release 8 -encoding UTF-8 -cp csframework.jar -sourcepath src/java -d hfs-classes @hfs.sources
jar --create --file hfsx.jar -C hfs-classes .

%install
install -Dm0644 hfsx.jar %buildroot%_javadir/hfsx.jar
install -Dm0644 csframework.jar %buildroot%_javadir/csframework.jar

%files
%doc dist/LICENSE.txt
%_javadir/hfsx.jar

%files -n catacombaeframework
%doc catacombaeframework-fc01a5f/LICENSE.txt
%_javadir/csframework.jar

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 2026.4.9-alt1
- Initial build for ALT.
