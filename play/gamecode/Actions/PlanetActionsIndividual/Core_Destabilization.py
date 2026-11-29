async def core_destabilization(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if chosen_planet != self.round_number:
        additional_tax = secondary_player.get_additional_costs_target_planet(chosen_planet)
        if primary_player.spend_resources(additional_tax):
            for i in range(primary_player.count_units_at_planet(chosen_planet)):
                if primary_player.get_card_given_pos(chosen_planet, i).get_card_type() == "Army":
                    if primary_player.get_cost_given_pos(chosen_planet, i) > 2:
                        if primary_player.get_ability_given_pos(chosen_planet, i) != "Frenzied Bloodthirster":
                            primary_player.assign_damage_to_pos(chosen_planet, i, 3, by_enemy_unit=False)
            for i in range(secondary_player.count_units_at_planet(chosen_planet)):
                if secondary_player.get_card_given_pos(chosen_planet, i).get_card_type() == "Army":
                    if secondary_player.get_cost_given_pos(chosen_planet, i) > 2:
                        if not secondary_player.get_immune_to_enemy_events(chosen_planet, i, power=True):
                            secondary_player.assign_damage_to_pos(chosen_planet, i, 3, by_enemy_unit=False)
            if chosen_planet != 0:
                for i in range(primary_player.count_units_at_planet(chosen_planet - 1)):
                    if primary_player.get_ability_given_pos(chosen_planet - 1, i) != "Frenzied Bloodthirster":
                        primary_player.assign_damage_to_pos(chosen_planet - 1, i, 1, by_enemy_unit=False)
                for i in range(secondary_player.count_units_at_planet(chosen_planet - 1)):
                    if not secondary_player.get_immune_to_enemy_events(chosen_planet - 1, i, power=True):
                        secondary_player.assign_damage_to_pos(chosen_planet - 1, i, 1, by_enemy_unit=False)
            if chosen_planet != 6:
                for i in range(primary_player.count_units_at_planet(chosen_planet + 1)):
                    if primary_player.get_ability_given_pos(chosen_planet + 1, i) != "Frenzied Bloodthirster":
                        primary_player.assign_damage_to_pos(chosen_planet + 1, i, 1, by_enemy_unit=False)
                for i in range(secondary_player.count_units_at_planet(chosen_planet + 1)):
                    if not secondary_player.get_immune_to_enemy_events(chosen_planet + 1, i, power=True):
                        secondary_player.assign_damage_to_pos(chosen_planet + 1, i, 1, by_enemy_unit=False)
            primary_player.resolve_played_any_event()
            self.action_cleanup()
        else:
            await self.send_update_message("Cannot target planet; insufficient resources for tax effects.")
