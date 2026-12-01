Name: assertj-swing
Version: 3.17.1
Release: alt1

Summary: Fluent API for testing Swing user interfaces
License: Apache-2.0 AND BSD-3-Clause AND CC-BY-2.5
Group: Development/Java
URL: https://github.com/assertj/assertj-swing

Source0: %{name}-%{version}.tar
Source1: assertj-parent-pom-2.2.1.pom
Source2: assertj-parent-pom-2.2.1-alt.patch
Source3: LICENSE-Apache-2.0.txt
Source4: LICENSE-JSR305-BSD-3-Clause.txt
Source5: NOTICE-JSR305-CC-BY-2.5.txt
Source6: NOTICE-FEST.txt
Patch0: %{name}-%{version}-alt.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: maven-local
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-clean-plugin
BuildRequires: maven-jar-plugin
BuildRequires: maven-install-plugin
BuildRequires: maven-resources-plugin
BuildRequires: maven-shade-plugin
BuildRequires: maven-compiler-plugin
BuildRequires: maven-surefire
BuildRequires: xorg-xvfb
BuildRequires: xvfb-run
BuildRequires: fonts-ttf-dejavu
BuildRequires: openbox-base
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(com.google.code.findbugs:jsr305)
BuildRequires: mvn(org.easytesting:fest-reflect)
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.mockito:mockito-core)
BuildRequires: mvn(nl.jqno.equalsverifier:equalsverifier)

%description
AssertJ Swing provides a fluent API for functional testing of Swing-based
applications. This source builds the core library from the upstream Maven reactor.

%prep
%setup -q
%patch0 -p1
cp %{SOURCE1} assertj-parent-pom-2.2.1.pom
patch -p1 -i %{SOURCE2}
install -pm 0644 %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} .

%build
if [ "$(getconf LONG_BIT)" -eq 32 ]; then
%mvn_build -s -- -DskipTests
else
xvfb-run -a sh -c '
  openbox --sm-disable > openbox-test.log 2>&1 &
  wm_pid=$!
  trap "kill $wm_pid 2>/dev/null || :" EXIT
  sleep 2
  kill -0 "$wm_pid" || exit 1
  "$@"
' sh %mvn_build -s
fi

%install
%mvn_install

%files -f .mfiles-assertj-swing
%doc README.md CONTRIBUTING.md licence-header.txt
%doc LICENSE-Apache-2.0.txt LICENSE-JSR305-BSD-3-Clause.txt
%doc NOTICE-JSR305-CC-BY-2.5.txt NOTICE-FEST.txt

%changelog
* Thu Nov 12 2026 Ivan Khanas <xeno@altlinux.org> 3.17.1-alt1
- Initial build for ALT.
