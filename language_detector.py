def detect_language_from_extension(filename):
    ext = filename.split('.')[-1].lower()
    mapping = {
        "py": "Python",
        "js": "JavaScript",
        "java": "Java",
        "cpp": "C++",
        "c": "C",
        "cs": "C#",
        "rb": "Ruby",
        "php": "PHP",
        "go": "Go"
    }
    return mapping.get(ext, "Unknown")

def is_convertible_file(filename):
    """Check if a file can be converted (has a supported programming language extension)"""
    ext = filename.split('.')[-1].lower()
    convertible_extensions = {
        "py", "js", "java", "cpp", "c", "cs", "rb", "php", "go", "ts", "rs", 
        "swift", "kt", "scala", "r", "pl", "lua", "jsx", "tsx", "vue", "html", 
        "css", "scss", "sass", "less", "sql", "sh", "bat", "ps1", "m", "mm", 
        "h", "hpp", "hxx", "cxx", "cc"
    }
    return ext in convertible_extensions

def is_non_convertible_file(filename):
    """Check if a file is non-convertible (text, markdown, pdf, etc.)"""
    ext = filename.split('.')[-1].lower()
    non_convertible_extensions = {
        "txt", "md", "pdf", "doc", "docx", "rtf", "odt", "csv", "json", "xml",
        "yaml", "yml", "ini", "cfg", "conf", "log", "bak", "tmp", "temp"
    }
    return ext in non_convertible_extensions

def get_target_extension(target_language):
    """Get the file extension for a target programming language"""
    mapping = {
        "python": "py",
        "javascript": "js",
        "typescript": "ts",
        "java": "java",
        "c++": "cpp",
        "c#": "cs",
        "go": "go",
        "rust": "rs",
        "swift": "swift",
        "kotlin": "kt",
        "php": "php",
        "ruby": "rb",
        "scala": "scala",
        "r": "r",
        "perl": "pl",
        "lua": "lua",
        "c": "c",
        "cpp": "cpp",
        "cs": "cs"
    }
    return mapping.get(target_language.lower(), "txt")
