func maxArea(heights []int) int {

	res := 0

	left := 0
	right := len(heights) - 1

	for (left < right) {
		area := (right - left) * min(heights[left], heights[right])
		res = max(res, area)

		if (heights[left] < heights[right]) {
			left++
		} else {
			right--
		}
	}

	return res
}
