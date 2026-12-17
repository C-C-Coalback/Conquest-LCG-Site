async def lekor_blight_tongue(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
        player_owning_card.headquarters[unit_pos].infection_lekor += 1
        await self.send_update_message(player_owning_card.get_name_given_pos(planet_pos, unit_pos) +
                                       " gained an infection token!")
        if player_owning_card.headquarters[unit_pos].infection_lekor > 1:
            self.queue_special_damage_begins_sound()
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, 3)
            player_owning_card.headquarters[unit_pos].infection_lekor = 0
        self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Card is not an army unit.")
