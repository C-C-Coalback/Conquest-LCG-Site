async def everlasting_rage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Khorne"):
            if primary_player.check_is_unit_at_pos(planet_pos, unit_pos):
                x_value = int(self.misc_target_choice)
                damage_on_unit = primary_player.get_damage_given_pos(planet_pos, unit_pos)
                if damage_on_unit > 0:
                    damage_to_remove = min(damage_on_unit, x_value)
                    primary_player.remove_damage_from_pos(planet_pos, unit_pos, damage_to_remove, healing=True)
                    primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, x_value,
                                                                  expiration="NEXT")
                    primary_player.resolve_played_any_event()
                    self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not a Khorne unit.")
