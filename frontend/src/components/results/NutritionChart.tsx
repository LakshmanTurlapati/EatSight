import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';
import Card from '../common/Card';
import { calculateMacroPercentages } from '../../utils/nutrition';
import { MACRONUTRIENT_COLORS } from '../../utils/constants';
import type { Nutrition } from '../../types';

interface NutritionChartProps {
  nutrition: Nutrition;
}

export default function NutritionChart({ nutrition }: NutritionChartProps) {
  const percentages = calculateMacroPercentages(nutrition);

  const data = [
    { name: 'Protein', value: percentages.protein },
    { name: 'Carbs', value: percentages.carbs },
    { name: 'Fat', value: percentages.fat },
  ];

  const colors = [MACRONUTRIENT_COLORS.protein, MACRONUTRIENT_COLORS.carbs, MACRONUTRIENT_COLORS.fat];

  return (
    <Card>
      <h3 className="text-lg font-bold mb-4">Macronutrient Breakdown</h3>
      <ResponsiveContainer width="100%" height={250}>
        <PieChart>
          <Pie
            data={data}
            cx="50%"
            cy="50%"
            innerRadius={60}
            outerRadius={100}
            paddingAngle={2}
            dataKey="value"
          >
            {data.map((_entry, index) => (
              <Cell key={`cell-${index}`} fill={colors[index]} />
            ))}
          </Pie>
          <Tooltip formatter={(value) => `${value}%`} />
          <Legend />
        </PieChart>
      </ResponsiveContainer>
    </Card>
  );
}
