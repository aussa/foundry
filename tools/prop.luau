local Prop = {}

Prop.properties = {
	prop = "food/banana",
}

function Prop.run(options)
	local name = string.match(options.prop, "[^/]+$")
	return {
		objects = {
			{
				from = "foundry",
				file = `{options.prop}/{name}.glb`,
				position = { 0, 0, 0 },
				angle = { 0, 0, 0 },
				scale = { 1, 1, 1 },
			},
		},
	}
end

return Prop
