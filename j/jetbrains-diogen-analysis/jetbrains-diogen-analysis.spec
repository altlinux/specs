Name: jetbrains-diogen-analysis
Version: 1.0.0
Release: alt1

Summary: Analyze JetBrains Platform freezes, stack traces and memory reports
License: Apache-2.0
Group: Development/Java
URL: https://packages.jetbrains.team/maven/p/ij/intellij-dependencies/org/jetbrains/diogen/diogen-analysis/
BuildArch: noarch

Source: %name-%version.tar
Source1: LICENSE.Apache-2.0
Patch1: 0001-Use-the-full-fastutil-library-for-Long2ObjectOpenHas.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: javapackages-local
BuildRequires: xmvn-tools
BuildRequires: java-17-openjdk-devel
BuildRequires: kotlin
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(com.hankcs:aho-corasick-double-array-trie)
BuildRequires: mvn(it.unimi.dsi:fastutil)

%description
Diogen Analysis processes thread dumps, freeze reports, exception stack
traces and out-of-memory reports produced by the JetBrains Platform.

%prep
%setup -q
%patch1 -p1
install -m0644 %SOURCE1 LICENSE.Apache-2.0

%build
export JAVA_HOME=%_jvmdir/java-17-openjdk
stdlib=$(xmvn-resolve org.jetbrains.kotlin:kotlin-stdlib)
trie=$(xmvn-resolve com.hankcs:aho-corasick-double-array-trie)
fastutil=$(xmvn-resolve it.unimi.dsi:fastutil)
mkdir -p target
kotlinc -no-stdlib -no-reflect -jvm-target 17 -XXLanguage:+UnnamedLocalVariables \
    -module-name org.jetbrains.diogen_diogen-analysis \
    -classpath "$stdlib:$trie:$fastutil" \
    org -d target/diogen-analysis-%version.jar
%mvn_artifact pom.xml target/diogen-analysis-%version.jar

%install
%mvn_install
# XMvn writes Maven coordinates into the manifest. Normalize the installed
# archive afterwards, retaining that manifest and every Kotlin resource.
jar_tool=%_jvmdir/java-17-openjdk/bin/jar
installed=%buildroot%_javadir/%name/diogen-analysis.jar
mkdir -p target/installed-contents
(cd target/installed-contents && "$jar_tool" xf "$installed")
"$jar_tool" --create --file "$installed" --no-manifest \
    --date=1980-01-01T00:00:02Z -C target/installed-contents .

%files -f .mfiles
%doc LICENSE.Apache-2.0

%changelog
* Mon Nov 30 2026 Ivan Khanas <xeno@altlinux.org> 1.0.0-alt1
- Initial build for ALT.
