Name:           pmd
Version:        7.8.0
Release:        1.2
Summary:        Extensible cross-language static code analyzer and copy-paste detector (CPD)
License:        BSD-style
URL:            https://pmd.github.io/
Source0:        https://github.com/pmd/pmd/releases/download/pmd_releases%%2F%{version}/pmd-dist-%{version}-bin.zip
BuildArch:      noarch

BuildRequires:  unzip
Requires:       java-21-openjdk
Requires:       bash

%description
PMD is a source code analyzer that finds common programming flaws and
identifies duplicated code blocks across all supported languages via CPD
(Python, JavaScript, TypeScript, C#, Java, Kotlin, Go, PHP, Ruby, SQL, etc.).

%prep
%setup -q -c -n pmd-src

%build
# Vérifie que les JARs de langages (Python, JS/TS, C#, etc.) sont bien présents dans l'archive
SRC_DIR="."
if [ -d "pmd-bin-%{version}" ]; then
    SRC_DIR="pmd-bin-%{version}"
fi

for lang in python javascript cs java; do
    if ! ls "${SRC_DIR}/lib/pmd-${lang}-"*.jar >/dev/null 2>&1; then
        echo "ERREUR: module de langage manquant pour ${lang}" >&2
        exit 1
    fi
done

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}/opt/pmd
mkdir -p %{buildroot}%{_bindir}

# Copie intégrale de l'archive (bin/, conf/, lib/ avec tous les JARs de langages)
if [ -d "pmd-bin-%{version}" ]; then
    cp -a pmd-bin-%{version}/* %{buildroot}/opt/pmd/
else
    cp -a * %{buildroot}/opt/pmd/
fi

chmod +x %{buildroot}/opt/pmd/bin/pmd
ln -s /opt/pmd/bin/pmd %{buildroot}%{_bindir}/pmd

%files
%dir /opt/pmd
/opt/pmd/*
%{_bindir}/pmd

%changelog
* Mon Dec 07 2026 Local Packager <packager@localhost> - 7.8.0-1.2
- Install into /opt/pmd without version suffix and verify all language modules are included.