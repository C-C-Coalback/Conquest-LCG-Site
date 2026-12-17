async def evolutionary_adaptation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        if primary_player.get_number() == game_update_string[1]:
            if primary_player.get_card_type_given_pos(planet_pos, unit_pos) == "Army" and \
                    primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Kroot"):
                if self.misc_target_choice == "Brutal":
                    primary_player.headquarters[unit_pos].brutal_eor = True
                if self.misc_target_choice == "Armorbane":
                    primary_player.headquarters[unit_pos].armorbane_eor = True
                if self.misc_target_choice == "Flying":
                    primary_player.headquarters[unit_pos].flying_eor = True
                if self.misc_target_choice == "Mobile":
                    primary_player.headquarters[unit_pos].mobile_eor = True
                if self.misc_target_choice == "Ranged":
                    primary_player.headquarters[unit_pos].ranged_eor = True
                if self.misc_target_choice == "Area Effect":
                    primary_player.headquarters[unit_pos].area_effect_eor = \
                        self.stored_area_effect_value
                name = primary_player.get_name_given_pos(planet_pos, unit_pos)
                if self.misc_target_choice == "Area Effect":
                    self.misc_target_choice += " (" + str(self.stored_area_effect_value) + ")"
                await self.send_update_message(
                    name + " gained " + self.misc_target_choice + "."
                )
                self.action_cleanup()
                self.action_object.position_of_actioned_card = (-1, -1)
