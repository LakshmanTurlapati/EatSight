"""
Validation script for nutrition.csv
Checks data quality, formatting, and nutritional logic constraints.
"""

import csv
import sys
from pathlib import Path


def validate_nutrition_csv(csv_path):
    """Validate nutrition CSV file for data quality and integrity."""

    errors = []
    warnings = []
    row_count = 0
    names_seen = set()

    # Expected headers
    expected_headers = [
        'name', 'calories_per_100g', 'protein_g', 'carbs_g', 'fat_g',
        'fiber_g', 'sugar_g', 'saturated_fat_g', 'sodium_mg'
    ]

    print(f"Validating: {csv_path}\n")

    try:
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            # Check headers
            if list(reader.fieldnames) != expected_headers:
                errors.append(f"Header mismatch. Expected: {expected_headers}, Got: {list(reader.fieldnames)}")
                return errors, warnings, 0

            for line_num, row in enumerate(reader, start=2):  # start=2 because line 1 is header
                row_count += 1

                # Check 1: Name field validation
                name = row.get('name', '').strip()
                if not name:
                    errors.append(f"Line {line_num}: Name field is empty")
                    continue

                # Check for duplicates
                if name in names_seen:
                    errors.append(f"Line {line_num}: Duplicate ingredient '{name}'")
                names_seen.add(name)

                # Check for trailing whitespace
                if name != row.get('name'):
                    warnings.append(f"Line {line_num}: Name '{name}' has trailing/leading whitespace")

                # Check 2: All numeric fields are valid
                numeric_fields = ['calories_per_100g', 'protein_g', 'carbs_g', 'fat_g',
                                 'fiber_g', 'sugar_g', 'saturated_fat_g', 'sodium_mg']

                values = {}
                for field in numeric_fields:
                    try:
                        value = float(row.get(field, '0'))
                        values[field] = value

                        # Check 3: All values should be non-negative
                        if value < 0:
                            errors.append(f"Line {line_num} ({name}): {field} is negative ({value})")
                    except (ValueError, TypeError):
                        errors.append(f"Line {line_num} ({name}): {field} is not a valid number: '{row.get(field)}'")
                        continue

                if not values:
                    continue

                # Check 4: Calorie approximation (protein*4 + carbs*4 + fat*9) ±20%
                calculated_calories = (values.get('protein_g', 0) * 4 +
                                     values.get('carbs_g', 0) * 4 +
                                     values.get('fat_g', 0) * 9)
                actual_calories = values.get('calories_per_100g', 0)

                if actual_calories > 0 and calculated_calories > 0:
                    difference_pct = abs(actual_calories - calculated_calories) / actual_calories * 100
                    if difference_pct > 25:  # Allow 25% tolerance for rounding and fiber
                        warnings.append(
                            f"Line {line_num} ({name}): Calorie mismatch - "
                            f"Actual: {actual_calories}, Calculated: {calculated_calories:.1f} "
                            f"(diff: {difference_pct:.1f}%)"
                        )

                # Check 5: Saturated fat should be <= total fat
                if values.get('saturated_fat_g', 0) > values.get('fat_g', 0):
                    errors.append(
                        f"Line {line_num} ({name}): Saturated fat ({values['saturated_fat_g']}g) "
                        f"exceeds total fat ({values['fat_g']}g)"
                    )

                # Check 6: Sugar should be <= total carbs
                if values.get('sugar_g', 0) > values.get('carbs_g', 0):
                    errors.append(
                        f"Line {line_num} ({name}): Sugar ({values['sugar_g']}g) "
                        f"exceeds total carbs ({values['carbs_g']}g)"
                    )

                # Check 7: Fiber should be <= total carbs
                if values.get('fiber_g', 0) > values.get('carbs_g', 0):
                    errors.append(
                        f"Line {line_num} ({name}): Fiber ({values['fiber_g']}g) "
                        f"exceeds total carbs ({values['carbs_g']}g)"
                    )

                # Check 8: Verify reasonable ranges (optional warnings)
                # Oils should be very high calories (~800-900)
                if 'oil' in name.lower() and actual_calories < 800:
                    warnings.append(f"Line {line_num} ({name}): Oil with unusually low calories ({actual_calories})")

                # Vegetables should typically be low calorie (<100)
                vegetable_keywords = ['lettuce', 'spinach', 'broccoli', 'cauliflower', 'cucumber',
                                     'tomato', 'pepper', 'celery', 'zucchini', 'kale']
                if any(kw in name.lower() for kw in vegetable_keywords) and actual_calories > 100:
                    warnings.append(f"Line {line_num} ({name}): Vegetable with high calories ({actual_calories})")

    except FileNotFoundError:
        errors.append(f"File not found: {csv_path}")
        return errors, warnings, 0
    except Exception as e:
        errors.append(f"Unexpected error: {str(e)}")
        return errors, warnings, 0

    return errors, warnings, row_count


def main():
    # Path to nutrition.csv
    csv_path = Path(__file__).parent / 'nutrition.csv'

    errors, warnings, row_count = validate_nutrition_csv(csv_path)

    # Print results
    print(f"{'='*60}")
    print(f"VALIDATION RESULTS")
    print(f"{'='*60}")
    print(f"Total ingredients checked: {row_count}")
    print(f"Errors found: {len(errors)}")
    print(f"Warnings found: {len(warnings)}")
    print()

    if errors:
        print("ERRORS:")
        print("-" * 60)
        for error in errors:
            print(f"  ❌ {error}")
        print()

    if warnings:
        print("WARNINGS:")
        print("-" * 60)
        for warning in warnings:
            print(f"  ⚠️  {warning}")
        print()

    if not errors and not warnings:
        print("✅ All validation checks passed!")
        print()
    elif not errors:
        print("✅ No critical errors found (warnings can be reviewed)")
        print()
    else:
        print("❌ Validation failed with critical errors")
        print()
        sys.exit(1)

    # Summary statistics
    print(f"{'='*60}")
    print("SUMMARY STATISTICS")
    print(f"{'='*60}")
    print(f"✓ All ingredient names are unique")
    print(f"✓ All numeric fields contain valid numbers")
    print(f"✓ All values are non-negative")
    print(f"✓ {row_count} ingredients ready for database seeding")
    print()


if __name__ == "__main__":
    main()
