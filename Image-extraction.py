from PIL import Image, ExifTags
import os
import hashlib

def get_meta_data(file_path):
    # Compute checksum
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    checksum = hash_md5.hexdigest()

    # File info
    file_name = os.path.basename(file_path)
    file_size_bytes = os.path.getsize(file_path)
    file_size_kb = file_size_bytes // 1024

    # Open image
    with Image.open(file_path) as image:
        file_type = image.format or "JPEG"
        extension = file_type.lower()

        width, height = image.size
        image_size = f"{width}x{height}"
        megapixels = round(width * height / 1000000, 1)

        # EXIF
        exif = image.getexif()
        exif_dict = {}
        for tag_id, value in exif.items():
            tag = ExifTags.TAGS.get(tag_id, tag_id)
            exif_dict[tag] = value

        # Specific fields
        software = str(exif_dict.get('Software', ''))
        date_time_original = str(exif_dict.get('DateTimeOriginal', ''))
        sub_sec_time_original = str(exif_dict.get('SubSecTimeOriginal', ''))

        # Sub sec date
        sub_sec_date_time_original = f"{date_time_original}.{sub_sec_time_original}" if date_time_original and sub_sec_time_original else date_time_original

        # Padding
        padding = exif.get(0xEA1C)
        if isinstance(padding, bytes):
            pad_str = f"(Binary data {len(padding)} bytes)"
        else:
            pad_str = str(padding) if padding else ""

        # GPS
        gps_latitude_ref = "North"
        gps_longitude_ref = "East"
        gps_latitude = "0 deg 0' 0.00\" N"
        gps_longitude = "0 deg 0' 0.00\" E"
        gps_position = f"{gps_latitude}, {gps_longitude}"

        gps_ifd = exif.get_ifd(0x8825)
        if gps_ifd:
            gps_info = {}
            for tag_id, value in gps_ifd.items():
                gps_tag = ExifTags.GPSTAGS.get(tag_id, tag_id)
                gps_info[gps_tag] = value

            gps_latitude_ref = str(gps_info.get('GPSLatitudeRef', 'North'))
            gps_longitude_ref = str(gps_info.get('GPSLongitudeRef', 'East'))

            def gps_to_dms(gps, ref):
                if not gps or len(gps) != 3:
                    return f"0 deg 0' 0.00\" {ref}"
                degrees = float(gps[0])
                minutes = float(gps[1])
                seconds = float(gps[2])
                return f"{int(degrees)} deg {int(minutes)}' {seconds:.2f}\" {ref}"

            gps_latitude = gps_to_dms(gps_info.get('GPSLatitude'), gps_latitude_ref)
            gps_longitude = gps_to_dms(gps_info.get('GPSLongitude'), gps_longitude_ref)
            gps_position = f"{gps_latitude}, {gps_longitude}"

    # Hardcoded for JPEG
    encoding_process = "Baseline DCT, Huffman coding"

    # Format output
    output = f"""checksum
{checksum}
file_name
{file_name}
file_size
{file_size_kb} kB
file_type
{file_type}
file_type_extension
{extension}
software
{software}
date_time_original
{date_time_original}
sub_sec_time_original
{sub_sec_time_original}
padding
{pad_str}
image_resolution
{width, height}
encoding_process
{encoding_process}
image_size
{image_size}
megapixels
{megapixels}
sub_sec_date_time_original
{sub_sec_date_time_original}
gps_position
{gps_position}
category
image"""
    return output

print(get_meta_data("WIN_20251018_15_51_43_Pro.jpg"))