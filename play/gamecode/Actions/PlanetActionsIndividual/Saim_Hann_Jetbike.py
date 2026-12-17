async def saim_hann_jetbike(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if not self.action_object.chosen_first_card:
        og_pla, og_pos = self.action_object.position_of_actioned_card
        if og_pla != chosen_planet:
            if (self.get_green_icon(og_pla) and self.get_green_icon(chosen_planet)) or\
                (self.get_red_icon(og_pla) and self.get_red_icon(chosen_planet)) or\
                    (self.get_blue_icon(og_pla) and self.get_blue_icon(chosen_planet)):
                self.action_object.chosen_first_card = True
                primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
                primary_player.move_unit_to_planet(og_pla, og_pos, chosen_planet)
                self.action_object.misc_target_planet = chosen_planet
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "That planet does not share a type with the original planet.")
