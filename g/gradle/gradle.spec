%define _unpackaged_files_terminate_build 1

%ifarch %ix86
%def_without java21plus
%else
%def_with java21plus
%endif

Name: gradle
Version: 9.9.3
Release: alt2

Summary: A highly scalable build automation tool
License: Apache-2.0
Group: Development/Java
Url: https://gradle.org
Vcs: https://github.com/gradle/gradle.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: %name-%version-tags.tar
Source3: commit.sh
Source4: gradle-api.gradle
Source5: gradle-api.pom
Source6: vendor-repository.init.gradle

Patch0: 0001-Gradle-adoptium-alt-patch.patch
Patch1: 0002-Gradle-set-buildtime-alt-patch.patch
Patch2: 0003-Gradle-set-git-specifications-alt-patch.patch
# Error Prone 2.43 and later are compiled for Java 21, which %ix86 has no JDK for.
# 2.42.0 is the last release still running on Java 17.
# The annotations artifact ships inside the distribution, so it stays at 2.50.0.
Patch4: 0005-Gradle-downgrade-error-prone-alt-patch.patch
Patch5: 0006-Gradle-limit-minify-heap-on-32-bit.patch
Patch6: 0007-Gradle-verify-bootstrap-jars.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: gradle
BuildRequires: rpm-build-java-osgi
BuildRequires: java-1.8.0-openjdk-devel
BuildRequires: java-11-openjdk-devel
BuildRequires: java-17-openjdk-devel
%{?_with_java21plus:BuildRequires: java-21-openjdk-devel}
%{?_with_java21plus:BuildRequires: java-25-openjdk-devel}
BuildRequires: git
BuildRequires: maven-local
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
%add_findreq_skiplist %_datadir/gradle/lib/plugins/org.eclipse.jgit.ssh.apache.agent-*.jar
Requires: jna-contrib

%description
Gradle is a highly scalable build automation tool designed to handle everything
from large, multi-project enterprise builds to quick development tasks across
various languages. Gradles modular, performance-oriented architecture
seamlessly integrates with development environments, making it a go-to solution
for building, testing, and deploying applications on Java, Kotlin, Scala,
Android, Groovy, C++, and Swift.

%package kotlin-dsl-plugin
Summary: Gradle Kotlin DSL plugin for offline builds
Group: Development/Java
Requires: %name = %EVR

%description kotlin-dsl-plugin
The Gradle Kotlin DSL plugin and Maven markers for compiling Kotlin build
logic in buildSrc and included builds.

%package api
Summary: Gradle API for IDE integration
Group: Development/Java

%description api
Gradle API and Tooling API classes for compiling IDE integration code.

%prep
%setup -a1 -a2
%autopatch -p1

%if_without java21plus
find -type f -name gradle.properties -print0 |
        xargs -r0 sed -i 's,-Xmx[0-9][0-9]*m,-Xmx1500m,'

# No JDK 21+ here, so run the daemon on the newest JDK this arch has.
# Upstream rewrites this file the same way for its Gradleception builds.
sed -i 's,^toolchainVersion=.*,toolchainVersion=17,' \
    gradle/gradle-daemon-jvm.properties
%endif

sed -i '/^toolchainUrl[.]/d' gradle/gradle-daemon-jvm.properties
rm -rf .gradle/jdks .gradle/wrapper/dists

cp %SOURCE3 .
chmod +x commit.sh

%build
export GRADLE_USER_HOME="$PWD/.gradle"

COMMITHASH=$(./commit.sh)

# Skip task :docs:javadocAll that requires .git directory.
gradle --version
gradle installAll \
  --init-script %SOURCE6 \
  :kotlin-dsl-plugins:publishToMavenLocal \
  -Dmaven.repo.local="$PWD/kotlin-dsl-maven" \
  -x :docs:javadocAll \
  %{!?_with_java21plus:-x :docs:compileJava} \
  %{?_with_java21plus:\
  -Porg.gradle.java.installations.paths="%_jvmdir/java-1.8.0-openjdk,%_jvmdir/java-11-openjdk,%_jvmdir/java-17-openjdk,%_jvmdir/java-21-openjdk,%_jvmdir/java-25-openjdk"\
  } \
  %{!?_with_java21plus:\
  -Porg.gradle.java.installations.paths="%_jvmdir/java-1.8.0-openjdk,%_jvmdir/java-11-openjdk,%_jvmdir/java-17-openjdk" \
  } \
  -Porg.gradle.java.installations.auto-detect=false \
  -Pgradle_installPath="$PWD/dist" \
  -PfinalRelease=true \
  -DbuildTimestampIso="$(date -u -d "@${SOURCE_DATE_EPOCH}" +"%%Y-%%m-%%d %%H:%%M:%%S")" \
  -DgitCommitId="$COMMITHASH" \
  -DgitBranch="sisyphus" \
  -Dorg.gradle.java.installations.auto-download=false \
  -Dorg.gradle.unsafe.isolated-projects=false \
  --no-configuration-cache \
  --no-build-cache \
  --offline \
  #

install -d .alt-gradle-api
install -m 644 %SOURCE4 .alt-gradle-api/build.gradle
printf "%%s\n" "rootProject.name = 'gradle-api'" > .alt-gradle-api/settings.gradle
dist/bin/gradle --offline --no-daemon -p .alt-gradle-api gradleApiJar

%install
install -d %buildroot%_datadir/gradle/lib
cp -a dist/lib/. %buildroot%_datadir/gradle/lib/
find %buildroot%_datadir/gradle/lib -type d -exec chmod 755 {} +
find %buildroot%_datadir/gradle/lib -type f -exec chmod 644 {} +

install -Dm 755 dist/bin/gradle \
  -t %buildroot%_datadir/gradle/bin/

install -d %buildroot%_bindir

ln -s %_datadir/gradle/bin/gradle \
  -t %buildroot%_bindir/

plugin_repo=$PWD/kotlin-dsl-maven/org/gradle/kotlin
set -- "$plugin_repo"/gradle-kotlin-dsl-plugins/*/*.pom
test "$#" -eq 1
jar=$(dirname "$1")/$(basename "$1" .pom).jar
%mvn_artifact "$1" "$jar"

find "$plugin_repo" -path '*.gradle.plugin/*' -name '*.pom' |
    sort > .kotlin-dsl-markers
test "$(wc -l < .kotlin-dsl-markers)" -eq 5
while IFS= read -r marker; do
    %mvn_artifact "$marker"
done < .kotlin-dsl-markers
sed 's/@VERSION@/%version/' %SOURCE5 >gradle-api.pom
%mvn_package org.jetbrains.intellij.deps:gradle-api api
%mvn_artifact gradle-api.pom .alt-gradle-api/build/libs/gradle-api-%version.jar
%mvn_install

%files
%doc LICENSE
%_bindir/gradle
%_datadir/gradle/

%files kotlin-dsl-plugin -f .mfiles

%files api -f .mfiles-api

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 9.9.3-alt2
- Fix FTBFS: resolve vendored build plugins offline.

* Tue Dec 01 2026 Ivan Khanas <xeno@altlinux.org> 9.9.3-alt1
- New version.
- Package the Gradle API for IDE integration.

* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 9.7.1-alt3
- Package the Kotlin DSL plugin for offline builds.

* Tue Aug 25 2026 Ivan Khanas <xeno@altlinux.org> 9.7.1-alt2
- Start to package descriptors.

* Fri Aug 21 2026 Ivan Khanas <xeno@altlinux.org> 9.7.1-alt1
- New version.

* Fri Oct 17 2025 Ivan Khanas <xeno@altlinux.org> 8.14.3-alt2
- Noarch packaging.

* Mon Aug 18 2025 Ivan Khanas <xeno@altlinux.org> 8.14.3-alt1
- New version.
- Change installation paths.

* Thu Jul 31 2025 Ivan Khanas <xeno@altlinux.org> 8.14.1-alt2
- Disable bootstrap.

* Thu May 29 2025 Ivan Khanas <xeno@altlinux.org> 8.14.1-alt1
- New version.
- Bootstrap build.

* Thu Apr 02 2020 Igor Vlasenko <viy@altlinux.ru> 4.4.1-alt2_3jpp8
- fixed build

* Mon Jul 15 2019 Igor Vlasenko <viy@altlinux.ru> 4.4.1-alt1_3jpp8
- new version

* Mon Jun 04 2018 Igor Vlasenko <viy@altlinux.ru> 4.3.1-alt3_7jpp8
- unbootstrap rebuild with new guava and objectweb-asm

* Mon Jun 04 2018 Igor Vlasenko <viy@altlinux.ru> 4.3.1-alt2_7jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Fri Jun 01 2018 Igor Vlasenko <viy@altlinux.ru> 4.3.1-alt1_7jpp8
- java fc28+ update

* Fri May 25 2018 Igor Vlasenko <viy@altlinux.ru> 4.3.1-alt1_5jpp8
- unbootstrap build

* Fri May 25 2018 Igor Vlasenko <viy@altlinux.ru> 4.3.1-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Tue Nov 21 2017 Igor Vlasenko <viy@altlinux.ru> 2.13-alt1_10jpp8
- fixed build with new checkstyle

* Sat Nov 04 2017 Igor Vlasenko <viy@altlinux.ru> 2.13-alt1_7jpp8
- rebuild with new xpp3

* Wed Dec 15 2016 Igor Vlasenko <viy@altlinux.ru> 2.12-alt1_1jpp8
- unbootstrap build

* Thu Dec 15 2016 Igor Vlasenko <viy@altlinux.ru> 2.12-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Tue Feb 23 2016 Igor Vlasenko <viy@altlinux.ru> 2.5-alt1_3jpp8
- unbootstrap build

* Sun Jan 31 2016 Igor Vlasenko <viy@altlinux.ru> 2.5-alt0.1jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies

* Thu Aug 07 2014 Igor Vlasenko <viy@altlinux.ru> 1.0-alt2_13jpp7
- rebuild with maven-local

* Tue Aug 05 2014 Igor Vlasenko <viy@altlinux.ru> 1.0-alt1_13jpp7
- new release

* Tue Aug 05 2014 Igor Vlasenko <viy@altlinux.ru> 1.0-alt1_9jpp
- bootstrap pack of jars created with jppbootstrap script
- temporary package to satisfy circular dependencies
