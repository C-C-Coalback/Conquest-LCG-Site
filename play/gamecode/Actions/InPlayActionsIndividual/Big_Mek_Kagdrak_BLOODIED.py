async def big_mek_kagdrak_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.position_of_actioned_card[0] == planet_pos:
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            if not player_owning_card.check_for_trait_given_pos(planet_pos, unit_pos, "Elite"):
                self.action_object.misc_target_unit = (planet_pos, unit_pos)
                self.action_object.misc_target_player = player_owning_card.name_player
                self.choices_available = ["Flying", "Armorbane", "Brutal",
                                          "Area Effect (1)", "Sweep (2)", "Retaliate (3)"]
                if primary_player.last_kagrak_trait in self.choices_available:
                    self.choices_available.remove(primary_player.last_kagrak_trait)
                self.choice_context = "Big Mek Kagdrak Keyword"
                self.name_player_making_choices = primary_player.name_player
                self.resolving_search_box = True
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  "Card is an Elite unit.")
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Card is not an army unit.")
