FORMATS = {
    "luma": ("luma-convert", "--encode"),
    "tavi": ("tavi-convert", "--compact", "--encode"),
    "nexo": ("nexo-convert", "--pack", "--strict", "--encode"),
}


def convert(format_name, filename, executor):
    program, *options = FORMATS[format_name]
    arguments = [program, *options, filename]
    return executor(arguments)
