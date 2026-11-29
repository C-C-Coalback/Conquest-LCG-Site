async def warpstorm(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    additional_tax = secondary_player.get_additional_costs_target_planet(chosen_planet)
    if primary_player.spend_resources(additional_tax):
        for i in range(primary_player.count_units_at_planet(chosen_planet)):
            if primary_player.get_card_given_pos(chosen_planet, i).get_is_unit():
                if not primary_player.get_card_given_pos(chosen_planet, i).get_attachments() and \
                        primary_player.get_ability_given_pos(chosen_planet, i) != "Frenzied Bloodthirster":
                    primary_player.assign_damage_to_pos(chosen_planet, i, 2, by_enemy_unit=False)
        for i in range(secondary_player.count_units_at_planet(chosen_planet)):
            if secondary_player.get_card_given_pos(chosen_planet, i).get_is_unit():
                if not secondary_player.get_card_given_pos(chosen_planet, i).get_attachments():
                    if not secondary_player.get_immune_to_enemy_events(chosen_planet, i, power=True):
                        secondary_player.assign_damage_to_pos(chosen_planet, i, 2, by_enemy_unit=False)
        primary_player.resolve_played_any_event()
        self.queue_special_damage_begins_sound()
        self.action_cleanup()
    else:
        await self.send_update_message("Cannot target planet; insufficient resources for tax effects.")
