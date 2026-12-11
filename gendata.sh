# Pad integer to width 5 with trailing zeros (effectively multiplying by 10^(width-len))
num=$1
width=$2
# This approach pads with spaces then replaces, but for integers, simple concatenation is often clearer:
padded="${num}$(printf '%0*d' $((width - ${#num})) 0)"
echo "$padded"
# Output: 12300
dd if=/dev/urandom of="test_${padded}mb.bin" bs=1M count=$padded status=progress