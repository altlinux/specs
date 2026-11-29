%define _unpackaged_files_terminate_build 1

Name: moneta
Version: 1.4.5
Release: alt1

Summary: Reference implementation of the Java Money and Currency API
License: Apache-2.0
Group: Development/Java
URL: https://javamoney.github.io/ri.html
VCS: https://github.com/JavaMoney/jsr354-ri.git
BuildArch: noarch

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(biz.aQute.bnd:bnd-maven-plugin)
BuildRequires: mvn(com.squareup.okhttp3:okhttp)
BuildRequires: mvn(jakarta.annotation:jakarta.annotation-api)
BuildRequires: mvn(javax.money:money-api)
BuildRequires: mvn(org.osgi:osgi.annotation)
BuildRequires: mvn(org.osgi:osgi.core)
BuildRequires: mvn(org.testng:testng)

%description
Moneta implements JSR 354 for representing, formatting and converting
monetary amounts. This package contains the Maven parent and aggregate POMs.

%package core
Summary: Moneta monetary amounts and currency providers
Group: Development/Java

%description core
Monetary amount types, currency units and formatting for the Java Money API.

%package convert
Summary: Moneta exchange rate conversion infrastructure
Group: Development/Java

%description convert
Base exchange rate providers and currency conversion support.

%package convert-ecb
Summary: European Central Bank exchange rates for Moneta
Group: Development/Java

%description convert-ecb
Moneta exchange rate providers backed by the European Central Bank.

%package convert-imf
Summary: International Monetary Fund exchange rates for Moneta
Group: Development/Java

%description convert-imf
Moneta exchange rate providers backed by the International Monetary Fund.

%package test
Summary: Moneta testing utilities
Group: Development/Java

%description test
Utilities for testing applications that use the Java Money API.

%prep
%setup
%pom_remove_parent .
%pom_xpath_inject pom:project \
    '<groupId>org.javamoney</groupId>'

%pom_xpath_remove -r \
    "pom:build/pom:extensions/pom:extension[pom:groupId='org.apache.maven.wagon']"
%pom_remove_plugin -r :exec-maven-plugin
%pom_remove_plugin -r :versions-maven-plugin
%pom_remove_plugin -r :maven-source-plugin
%pom_remove_plugin -r :jacoco-maven-plugin
%pom_remove_plugin -r :maven-dependency-plugin
%pom_xpath_remove -r \
    "//pom:plugin[pom:artifactId='bnd-maven-plugin']/pom:dependencies"

# The aggregate POM includes the converters, which build after the core.
%pom_remove_dep org.javamoney:moneta moneta-core
# This integration test reads current rates from the ECB and IMF.
test_config=$(cat <<'EOF'
<plugin>
  <groupId>org.apache.maven.plugins</groupId>
  <artifactId>maven-surefire-plugin</artifactId>
  <configuration>
    <test>*,!CompoundRateProviderTest,!DefaultMonetaryAmountFormatTest#testParseDifferentStyles</test>
  </configuration>
</plugin>
EOF
)
%pom_xpath_inject pom:build/pom:plugins "$test_config" moneta-core

# The remaining converter integration tests fetch exchange rates over HTTP.
%pom_xpath_inject \
    "pom:build/pom:plugins/pom:plugin[pom:artifactId='maven-surefire-plugin']/pom:configuration" \
    '<test>ExchangeRateTypeTest</test>' \
    moneta-convert/moneta-convert-ecb
imf_tests=ExchangeRateTypeTest,IMFHistoricalTypeTest
imf_tests+=,IMFRemoteSearchTest#shouldReturnErrorWhenYearMonthIsNull
imf_tests+=,IMFRemoteSearchCallableTest#shouldReturnErrorWhenIMFHistoricalTypeIsNull
imf_tests+=+shouldReturnErrorWhenYearMonthIsNull
imf_config=$(printf '<plugin><artifactId>maven-surefire-plugin</artifactId>
  <configuration><test>%%s</test></configuration></plugin>' "$imf_tests")
%pom_xpath_inject pom:build/pom:plugins "$imf_config" \
    moneta-convert/moneta-convert-imf

%pom_change_dep org.javamoney.moneta:moneta-core \
    org.javamoney.moneta:moneta-core:%version moneta-test

%build
%mvn_package :moneta-parent %name
%mvn_package :moneta-convert-parent %name
%mvn_package :moneta %name
%mvn_package :moneta-core core
%mvn_package :moneta-convert convert
%mvn_package :moneta-convert-ecb convert-ecb
%mvn_package :moneta-convert-imf convert-imf
%mvn_package :moneta-test test
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE.txt

%files core -f .mfiles-core

%files convert -f .mfiles-convert

%files convert-ecb -f .mfiles-convert-ecb

%files convert-imf -f .mfiles-convert-imf

%files test -f .mfiles-test

%changelog
* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.4.5-alt1
- Initial build for ALT.
